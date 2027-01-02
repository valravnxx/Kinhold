// Kinhold 2 — los trabajos del tablón (lógica pura): qué se ofrece en cada puerto, qué tareas lleva y cuánto se paga por cada una.
// Nadie tiene barco propio. Se coge un trabajo, se embarca en un cúter de la casa y se cobra por embarcar y por lo que se hace.
// Para añadir un tipo de trabajo o una tarea de otro barco o de otro minijuego: una línea en TIPOS o en PAGA, y llamar a nave.hecha(tarea, quién).
import { PUERTOS, bocaDe } from './puertos.js';
export const PLAZAS = 4, OFERTAS = 5, REPONE = 45;
// reales por cada vez que se hace la tarea
export const PAGA = { carga: 9, trinca: 10, amarra: 6, mayor: 12, cana: 12, bomba: 10, cabo: 10, descarga: 8, carreta: 16, aparejo: 11, braza: 11, calar: 14, pez: 3, remendar: 10, salar: 2, pesar: 8 };
// cada tipo: lo que se cobra por embarcar y cuántas veces se paga cada tarea
export const TIPOS = {
  carga: { base: 26, tareas: { carga: 1, trinca: 1, amarra: 1, mayor: 1, braza: 2, cana: 1, bomba: 1, cabo: 1, descarga: 1 } },
  mano: { base: 34, tareas: { trinca: 1, amarra: 1, mayor: 1, cana: 1, bomba: 1, cabo: 1 }, barriles: true },
  balandra: { base: 46, tareas: { carga: 1, trinca: 1, amarra: 1, mayor: 1, braza: 2, cana: 1, bomba: 1, cabo: 1, descarga: 1 }, nave: 'balandra' },
  urca: { base: 58, tareas: { carga: 1, trinca: 1, amarra: 1, mayor: 1, braza: 3, cana: 1, bomba: 1, cabo: 1, descarga: 1, carreta: 2, aparejo: 4 }, nave: 'urca' },
  bergantin: { base: 52, tareas: { carga: 1, trinca: 1, amarra: 1, mayor: 1, braza: 3, cana: 1, bomba: 1, cabo: 1, descarga: 1, carreta: 1, aparejo: 4 }, nave: 'bergantin' },
  // la fragata es de guerra: no lleva mercancía, se abastece para la patrulla
  fragata: { base: 64, tareas: { carga: 1, trinca: 1, amarra: 1, mayor: 1, braza: 3, cana: 1, bomba: 1, cabo: 1, descarga: 1 }, nave: 'fragata' },
  // la pesca (pesca.js): sale con sal y cestos, cala la red, la cobra, de vuelta remienda y sala, y vende en la lonja. Un sueldo pequeño y, aparte, cada faena. Lo que dé la venta es del dueño del barco
  pesca: { base: 32, tareas: { carga: 1, amarra: 1, mayor: 1, cana: 1, calar: 1, pez: 7, remendar: 1, salar: 7, bomba: 1, cabo: 1, descarga: 1, pesar: 1 } },
  agua: { base: 38, tareas: { amarra: 1, mayor: 1, bomba: 3, cabo: 1 }, fuga: true } };
// lo que se manda desde cada puerto y en qué va: b barril, c caja, s saco, f fardo; de la pesca, p cesto de pescado fresco, j cajón de salado. De cuatro a ocho bultos, según el viaje
export const LETRAS = 'bcsfpj', CLASES = ['barril', 'caja', 'saco', 'fardo', 'cesto', 'cajon'], MERCANCIAS = [[['Harina y vino', 'bbss'], ['Herramienta y brea', 'cbcbc'], ['Velas y jabón', 'ccsc']], [['Azúcar y ron', 'sbsb'], ['Tabaco y miel', 'fbffb'], ['Pescado en salazón y lana', 'bfbf']]];
// la balandra lleva más
export const MAYORES = [[['Paño, vino y clavos', 'ffbfbc'], ['Aceite, harina y loza', 'bsbscs']], [['Azúcar, ron y cacao', 'sbssbs'], ['Tabaco, sal y cueros', 'fbfsff']]];
// y los grandes, además de seis bultos, dos piezas que no se pueden llevar a mano: van en la carreta y las iza el barco (pesada.js)
export const DOBLES = [[['Vino, madera y herramienta', 'cbcbcf', ['pipa', 'pipa']], ['Lana, aceite y velamen', 'ssbfsb', ['bala', 'pipa']]], [['Azúcar, melaza y algodón', 'sbfbsf', ['cajon', 'bala']], ['Cacao, ron y loza', 'csbbcs', ['pipa', 'loza']]]], RANCHO = [[['Agua, galleta y lona', 'bbssbfcs'], ['Vino, tocino y herramienta', 'bbcbscsc']], [['Agua, sal y carne seca', 'bbsbcsbs'], ['Ron, cacao y mantas', 'bbsfbsfc']]], // lo que va y viene de Los Hornos: allí no hay más que coral y leña de la isla; todo lo demás se lo llevan, y de allí sale la cal
ABASTO = { cuter: [['Leña, agua y harina', 'fbbs'], ['Sal, vino y herramienta', 'sbcbs'], ['Galleta y aceite', 'sbsb']], balandra: [['Leña, sal y agua', 'ffsbbf'], ['Harina, vino y loza', 'sbscbs']] }, CAL = { cuter: [['Cal en barriles', 'bbbb'], ['Cal y cueros', 'bbfbb'], ['Cal apagada', 'bsbs']], balandra: [['Cal para la muralla', 'bbbbbb'], ['Cal, coral y cueros', 'bbcfbb']] }, HORNOS = 2,
// los pueblos de fuera: cada uno manda lo que se le ve hacer y pide lo que gasta en hacerlo (PROPUESTA de Claude, sin aprobar). De qué puerto a cuál
RUTAS = {
  '0-3': { cuter: [['Harina, vino y cabo', 'sbcs']], balandra: [['Víveres, lona y clavos', 'bsfcbs'], ['Cabo, harina y herramienta', 'csbscf'], ['Cal, sebo y vino', 'bcbsbc']] },
  '3-0': { cuter: [['Brea y estopa', 'bbfb']], balandra: [['Brea y duelas', 'bbfbfb'], ['Tablilla, brea y resina', 'fbcfbb'], ['Brea, carbón y corteza', 'bsbsfb']] },
  '2-4': { cuter: [['Sal y barriles vacíos', 'sbsb'], ['Cal para curtir y harina', 'bsbsb'], ['Sal, vino y cuchillos', 'sbcs']] },
  '4-2': { cuter: [['Carne salada', 'bbbb'], ['Cueros y sebo', 'fcffc'], ['Tasajo, velas y cueros', 'bcfb']] },
  '1-5': { cuter: [['Azúcar, tabaco y miel', 'sfbs']], balandra: [['Azúcar, ron y tabaco', 'sbfsbf'], ['Pescado en salazón y lana', 'bfbfsb'], ['Cacao, miel y cueros', 'sbfbsf']] },
  // El Tejar da teja, ladrillo y loza, y pide lo que gasta el horno y come su gente
  '5-6': { cuter: [['Víveres y herramienta', 'bscs']], balandra: [['Harina, vino y herramienta', 'sbcsbc'], ['Aceite, cabo y paño', 'bfcfbs'], ['Carne salada, velas y vino', 'bcbbsb']] },
  '6-5': { cuter: [['Teja y loza', 'cccc']], balandra: [['Teja y ladrillo', 'cccccc'], ['Loza y tinajas', 'cbcbcc'], ['Teja, loza y barro fino', 'ccsccs']] },
  '2-6': { cuter: [['Cal y sal', 'bbsb'], ['Cal, leña y vino', 'bffb'], ['Cal apagada y cueros', 'sbfsb']] },
  '6-2': { cuter: [['Loza y teja', 'cccc'], ['Tinajas y ladrillo', 'bcbcc']] },
  '5-1': { cuter: [['Aceite, loza y paño', 'bcfb']], balandra: [['Aceite, loza y papel', 'bcbfcb'], ['Vino, hierro y paño', 'bcfbcf'], ['Correo, herramienta y jabón', 'fccbcf']] } }, CARGAS = { cuter: MERCANCIAS, balandra: MAYORES, urca: DOBLES, bergantin: DOBLES, fragata: RANCHO };
export const PERTRECHOS = [['Sal, cestos y redes', 'bcf'], ['Sal, boyas y cabos', 'bcc']];
export const cargasDe = (barco, de, a) => RUTAS[de + '-' + a]?.[barco] || (a === HORNOS ? ABASTO[barco] : de === HORNOS ? CAL[barco] : null) || CARGAS[barco][de] || CARGAS[barco][0];
// ---- la carga de un viaje. l: dónde está cada bulto, por orden de llegada (el último es el de arriba); lo que no está en ninguna lista va en brazos o suelto
export const nuevoEncargo = (de, a, que, p, donde = 'muelle', pes = null) => { const e = { de, a, que, p, ...(pes ? { pes: { t: pes.map(k => ['pipa', 'cajon', 'bala', 'loza'].indexOf(k)), e: (donde === 'muelle' ? 'a' : 'b').repeat(pes.length), g: pes.map(() => 0) } } : {}), n: p.length, l: { muelle: [], bodega: [], entregados: [] }, muelle: 0, bodega: 0, entregados: 0, ya: '' }; for (let i = 0; i < p.length; i++) mete(e, donde, i); return e; };
export function mete(e, d, i) { e.l[d].push(i); e[d] = e.l[d].length; }
export function saca(e, d) { if (!e.l[d].length) return null; const i = e.l[d].pop(); e[d] = e.l[d].length; return i; }
export const claseDe = (e, i) => LETRAS.indexOf(e.p[i]), encima = (e, d) => claseDe(e, e.l[d].at(-1));
// lo que no aparece en ninguna lista (iba en brazos cuando se apagó el servidor) vuelve al montón o a la bodega
export function cuadra(e, d) { const hay = new Set(Object.values(e.l).flat()), fuera = new Set(e.fuera || []); for (let i = 0; i < e.p.length; i++) if (!hay.has(i) && !fuera.has(i)) mete(e, d, i); }
const BARCOS = ['La Gaviota', 'El Cormorán', 'Santa Lucía', 'La Golondrina', 'El Alcatraz', 'San Telmo', 'La Collalba', 'El Zarapito', 'Santa Inés', 'La Sirena', 'El Vencejo', 'San Roque', 'La Tramontana', 'El Delfín', 'San Simón', 'La Paloma', 'El Albatros', 'Santa Elvira', 'La Marea', 'San Elmo', 'El Cernícalo', 'La Bonanza', 'Santa Clara', 'El Alción', 'La Concha', 'El Pelícano', 'Santa Rosa', 'San Blas', 'La Estrella', 'El Rabihorcado', 'La Almiranta', 'San Cristóbal', 'El Petrel', 'Santa Catalina', 'La Fortuna', 'El Chorlito'];
// los trabajos que se cargan desde el almacén
export const conAlmacen = t => t.tipo === 'carga' || t.tipo === 'balandra' || t.tipo === 'urca' || t.tipo === 'bergantin' || t.tipo === 'fragata' || t.tipo === 'pesca';
export const total = t => t.base + Object.entries(t.tareas).reduce((s, [k, n]) => s + PAGA[k] * n, 0);
export class Tablon {
  constructor() { this.l = PUERTOS.map(() => []); this.sig = 1; this.espera = PUERTOS.map(() => -1); this.vuelta = PUERTOS.map(() => 0); PUERTOS.forEach((_, p) => { while (this.l[p].length < OFERTAS) this.pone(p, []); }); }
  // siempre hay uno de cada tipo; el que falta es el que sale
  pone(p, usados) { const tipo = Object.keys(TIPOS).filter(k => k !== 'bergantin' && k !== 'fragata' && k !== 'pesca').find(k => !this.l[p].some(o => o.tipo === k)) || 'carga', T = TIPOS[tipo], i = this.sig++, no = new Set([...usados, ...this.l.flat().map(o => o.barco)]), a = p ? 0 : 1, M = cargasDe(T.nave || 'cuter', p, a), [que, bultos, pes] = tipo === 'agua' ? [null, null] : M[(this.vuelta[p]++) % M.length], mitad = bultos ? Math.ceil(bultos.length / 2) : 0; let b = (i * 7) % BARCOS.length; for (let k = 0; k < BARCOS.length && no.has(BARCOS[b]); k++) b = (b + 1) % BARCOS.length; this.l[p].push({ id: 't' + i, tipo, nave: T.nave || 'cuter', que, bultos, barco: BARCOS[b], de: p, a, base: T.base, tareas: Object.fromEntries(Object.entries(T.tareas).filter(([k]) => !pes || (k !== 'carreta' && k !== 'aparejo')).map(([k, n]) => [k, k === 'carga' || k === 'descarga' ? mitad : n])) }); }
  quita(id, hora) { for (let p = 0; p < this.l.length; p++) { const k = this.l[p].findIndex(o => o.id === id); if (k < 0) continue; if (this.espera[p] < 0) this.espera[p] = hora + REPONE; return this.l[p].splice(k, 1)[0]; } return null; }
  // un trabajo dejado antes de salir deja su sitio a otro igual
  vuelve(p, usados) { if (this.l[p].length < OFERTAS) this.pone(p, usados); if (this.l[p].length >= OFERTAS) this.espera[p] = -1; }
  // repone de uno en uno; dice en qué puertos ha cambiado
  paso(hora, usados) { const c = []; for (let p = 0; p < this.l.length; p++) { if (this.espera[p] < 0 || hora < this.espera[p]) continue; this.pone(p, usados); this.espera[p] = this.l[p].length < OFERTAS ? hora + REPONE : -1; c.push(p); } return c; }
}
// por dónde lleva Mateo el barco de un puerto a otro: por aguas limpias (lo comprueba la prueba del mundo)
const PASOS = { '0-1': [{ x: -6600, z: -7600 }, { x: -3900, z: -7300 }], '0-2': [{ x: -3500, z: -2000 }, { x: 0, z: 4000 }], '2-0': [{ x: 0, z: 4000 }, { x: -1500, z: -4000 }, { x: -6500, z: -5500 }, { x: -7000, z: -8000 }], '0-3': [{ x: -7000, z: -8800 }, { x: 2200, z: -20900 }], '2-4': [{ x: -1300, z: 4700 }, { x: -8000, z: 9700 }],
  // a San Telmo: su bahía se abre al sur de la isla grande
  '5-6': [{ x: 15000, z: -1300 }, { x: 17700, z: 1100 }], '2-6': [{ x: 14550, z: 3650 }], '0-6': [{ x: -6600, z: -7600 }, { x: -4200, z: -5700 }, { x: -2550, z: -5350 }, { x: 18000, z: 1100 }], '1-6': [{ x: -4300, z: -6620 }, { x: -4050, z: -5750 }, { x: -2850, z: -5400 }, { x: 18000, z: 1100 }], '3-6': [{ x: 2200, z: -20900 }, { x: 1100, z: -18300 }, { x: 1300, z: -15000 }, { x: 2000, z: -11000 }, { x: 2550, z: -7400 }, { x: 17400, z: 1100 }], '4-6': [{ x: -8000, z: 9700 }, { x: -5400, z: 7550 }, { x: 16350, z: 2450 }],
  '0-5': [{ x: -6600, z: -7600 }, { x: -4200, z: -5700 }, { x: -2400, z: -5350 }, { x: 6000, z: -6700 }, { x: 8650, z: -7500 }], '1-5': [{ x: -4300, z: -6620 }, { x: -4050, z: -5750 }, { x: -2400, z: -5350 }, { x: 6000, z: -6700 }, { x: 8650, z: -7500 }], '2-5': [{ x: 200, z: 4300 }, { x: 6000, z: -6700 }, { x: 8650, z: -7500 }], '3-5': [{ x: 2200, z: -20900 }, { x: 1100, z: -18300 }, { x: 1300, z: -15000 }, { x: 2000, z: -11000 }, { x: 2000, z: -7400 }, { x: 6000, z: -6700 }, { x: 8650, z: -7500 }], '4-5': [{ x: -8000, z: 9700 }, { x: -3000, z: 0 }, { x: 6000, z: -6700 }, { x: 8650, z: -7500 }] };
// cada sentido va por su lado, a 45 m del centro y por la derecha: los que se cruzan no se encuentran de frente
const LADO = 45;
// cómo se dice a dónde se va
export const destinoDe = t => t.tipo === 'pesca' ? t.de === HORNOS ? 'el caladero de Los Hornos' : 'el Bajo de Enmedio' : PUERTOS[t.a].nombre;
export const rutaEntre = (a, b) => { const l = [bocaDe(a), ...(PASOS[a + '-' + b] || [...(PASOS[b + '-' + a] || [])].reverse()), bocaDe(b)], n = l.length; return l.slice(1).map((q, k) => { const i = k + 1, p = l[i - 1], s = l[Math.min(n - 1, i + 1)], u = Math.atan2(s.x - p.x, s.z - p.z); return { x: q.x - Math.cos(u) * LADO, z: q.z + Math.sin(u) * LADO, ...(i === n - 1 ? { puerto: b } : {}) }; }); };
