// Kinhold 2 — la ficha de cada barco (lógica pura): su suelo, sus medidas, sus puestos y cómo atraca. Una nave lleva la suya en n.F, y nadie
// más guarda un sitio de un barco concreto: para un barco nuevo, su suelo (como barco.js o balandra.js) y una ficha aquí.
import * as cuter from './barco.js'; import * as balandra from './balandra.js'; import { suelos, crearCamino } from './suelos.js'; import URCA from './urca.json' with { type: 'json' };
// la clase de cada barco, para decirla siempre junto a su nombre: «el cúter La Golondrina»
const CLASE = { cuter: ['el', 'cúter'], balandra: ['la', 'balandra'], urca: ['la', 'urca'], bergantin: ['el', 'bergantín'] }, alta = t => t[0].toUpperCase() + t.slice(1);
export const claseDeBarco = tipo => alta(CLASE[tipo][1]), conClase = (tipo, nombre) => `${CLASE[tipo].join(' ')} ${nombre}`, ConClase = (tipo, nombre) => alta(conClase(tipo, nombre));
const urca = suelos(URCA), UP = URCA.puestos;
const lim = (x, a, b) => Math.max(a, Math.min(b, x));
// los dos atraques del muelle. El segundo se toma con la proa a tierra: así el portalón de estribor queda siempre en el muelle.
// giro: rumbo respecto al muelle; pas: dónde cae la pasarela; popa y proa: su noray; lado: a qué banda del muelle
const atraques = (x, portal) => [{ x, z: 48, giro: 0, pas: 48 + portal, popa: 0, proa: 1, lado: 1 }, { x: -x, z: 46, giro: Math.PI, pas: 46 - portal, popa: 3, proa: 2, lado: -1 }];
// cada faena se hace en un puesto, y en un puesto trabaja una persona. El segundo número, a cuánto se alcanza
const puestos = s => ({ driza: [s.DRIZA, 1.3], proa: [s.PROA, 1.6], popa: [s.POPA, 1.5], molinete: [s.MOLINETE, 1.2], bomba: [s.BOMBA, 1.0], bomba2: [s.BOMBA2, 1.1], molinete2: [s.MOLINETE2, 1.2], bodega: [s.BODEGA, 1.1] });
const ficha = (tipo, suelo, s) => { const f = { tipo, ...suelo, ...s, ATRAQUES: atraques(s.separa, s.PORTALON.z), TRINCA: s.ARGOLLAS.a[0] }; f.SITIO = puestos(f); f.APOYO ||= [[4, 0, 1], [5, 2, 3]]; return Object.freeze(f); };
// el camino de Mateo por la cubierta del cúter: por las bandas, cruzando por popa del palo
const viaCuter = (a, c) => { const s = Math.sign(a.x || 1) || 1, e = Math.sign(c.x || -1) || -1, zc = -6 + (c.z > 0 ? 8.75 : 0); return [{ x: s * .98, z: lim(a.z, -6.2, 3) }, ...(e !== s ? [{ x: s * .98, z: zc }, { x: e * .98, z: zc }] : []), { x: e * .98, z: lim(c.z, -6.2, 3) }, { x: c.x, z: c.z }]; };
const viaBalandra = (a, c) => { const l = balandra.camino({ x: a.x, z: a.z, nivel: 'cubierta' }, { x: c.x, z: c.z, nivel: 'cubierta' }); return l ? l.slice(1).map(q => ({ x: q.x, z: q.z })) : [{ x: c.x, z: c.z }]; };
const viaUrca = (a, c) => { const l = urca.camino({ x: a.x, z: a.z, nivel: 'cubierta' }, { x: c.x, z: c.z, nivel: 'cubierta' }); return l ? l.slice(1).map(q => ({ x: q.x, z: q.z })) : [{ x: c.x, z: c.z }]; };
export const BARCOS = {
  cuter: ficha('cuter', cuter, { M: cuter.CUTER, camino: crearCamino(cuter.anda), nombre: 'cúter', un: 'un cúter', separa: 5.72, medio: 1.35, via: viaCuter,
    TIMON: { x: .56, z: -6.32 }, BITACORA: { x: .62, z: -5.3 }, DRIZA: { x: 0, z: 1.04 }, POPA: { x: -1.05, z: -7.0 }, PROA: { x: -.95, z: 6.7 }, PORTALON: { x: -1.85, z: -2.55 }, BOMBA: { x: .62, z: 1.28 }, BOMBA2: { x: .60, z: 2.30 }, MOLINETE: { x: -1.02, z: 5.15 }, MOLINETE2: { x: 1.02, z: 5.15 },
    // por dónde se entra desde la pasarela, dónde espera Mateo, desde dónde iza los foques, de qué sitio sale el cabo que se lanza y dónde se deja a quien no tiene sitio
    DENTRO: { x: -1.35, z: -2.55 }, ESPERA: { x: -1.05, z: -3.4 }, FOQUES: { x: -.95, z: 3.0 }, MANO_PROA: { x: -1.15, z: 6.7 }, RESPIRO: { x: .98, z: -4 }, ANCLA: [1.86, 6.85],
    // de la pasarela a la bodega
    A_BODEGA: [[-1.35, -2.55], [-1.05, -2.95], [0, -2.95], [0, .3], [.74, .46]],
    ARGOLLAS: { a: [1.05, -.03], b: [1.05, .97], c: [1.93, -.03], d: [1.93, .97] }, PUNTA: [.8, .5], LIMP: [.6, 2.1, -.4, 1.3], SUELTA: [.80, .46, -1.2],
    enHuecoB: (x, z) => Math.abs(x) < .60 && z > -2.2 && z < -.1, hueco: { a: -2.15, b: -.1 }, baja: () => 1, LARGO: 7.6, enPortal: w => Math.abs(w + 2.55) < .55, BORDE: -1.75, SC: 0 }),
  balandra: ficha('balandra', balandra, { M: balandra.NAVE, nombre: 'balandra', un: 'una balandra', separa: 6.55, medio: 2.0, via: viaBalandra,
    TIMON: { x: .56, z: -8.9 }, BITACORA: { x: .80, z: -7.05 }, DRIZA: { x: 0, z: 2.24 }, POPA: { x: -1.65, z: -9.05 }, PROA: { x: -2.0, z: 7.3 }, PORTALON: { x: -2.6, z: -1.62 }, BOMBA: { x: .62, z: 1.98 }, BOMBA2: { x: .60, z: 3.0 }, MOLINETE: { x: -1.32, z: 7.0 }, MOLINETE2: { x: 1.32, z: 7.0 },
    DENTRO: { x: -2.40, z: -1.62 }, ESPERA: { x: -1.2, z: -4.8 }, FOQUES: { x: -.95, z: 2.90 }, MANO_PROA: { x: -2.2, z: 7.3 }, RESPIRO: { x: 1.0, z: -4.7 }, ANCLA: [balandra.NAVE.ancla[0], balandra.NAVE.ancla[2]],
    A_BODEGA: null, ARGOLLAS: { a: [-1.15, -.10], b: [-1.15, 1.0], c: [-.27, -.10], d: [-.27, 1.0] }, PUNTA: [-1.40, .48], LIMP: [-1.6, -.1, -.42, 1.28], SUELTA: [-1.42, .44, -1.2],
    enHuecoB: (x, z) => !!balandra.enHueco(x, z), baja: z => balandra.pendiente(z), LARGO: 9.9, enPortal: w => Math.abs(w + 1.62) < .46, BORDE: -2.6, SC: .075 }),
  // la urca: tres palos y la bodega más grande. Lleva ocho bultos: cuatro abajo y cuatro encima
  urca: ficha('urca', urca, { M: URCA, nombre: 'urca', un: 'una urca', separa: 7.0, medio: 2.3, via: viaUrca,
    TIMON: UP.TIMON, BITACORA: UP.BITACORA, DRIZA: UP.DRIZA, POPA: UP.POPA, PROA: UP.PROA, PORTALON: UP.PORTALON, BOMBA: UP.BOMBA, BOMBA2: UP.BOMBA2, MOLINETE: UP.MOLINETE, MOLINETE2: UP.MOLINETE2,
    DENTRO: UP.DENTRO, ESPERA: UP.ESPERA_MATEO, FOQUES: UP.FOQUES, MANO_PROA: UP.MANO_PROA, RESPIRO: UP.RESPIRO, ANCLA: [URCA.ancla[0], URCA.ancla[2]],
    ESTIBA: [[-.94, 1.65], [-.94, 2.13], [-.48, 1.67], [-.48, 2.15], [-.92, 1.67], [-.92, 2.12], [-.49, 1.68], [-.49, 2.13]], APOYO: [[4, 0, 0], [5, 1, 1], [6, 2, 2], [7, 3, 3]], A_BODEGA: null, ARGOLLAS: { a: [-1.15, 1.35], b: [-1.15, 2.45], c: [-.27, 1.35], d: [-.27, 2.45] }, PUNTA: [-1.40, 1.93], LIMP: [-1.6, -.1, 1.03, 2.73], SUELTA: [-1.42, 1.89, -1.2],
    enHuecoB: (x, z) => !!urca.enHueco(x, z), baja: z => urca.pendiente(z), LARGO: 12.7, enPortal: w => Math.abs(w + 2.35) < .46, BORDE: -2.84, SC: .075 }) };
// el camino a la bodega de la balandra y de la urca se busca una vez
for (const k of ['balandra', 'urca']) { const B = BARCOS[k], l = B.camino({ ...B.DENTRO, nivel: 'cubierta' }, { ...B.BODEGA, nivel: 'sollado' }); if (!l) throw Error('no hay camino a la bodega: ' + k); BARCOS[k] = Object.freeze({ ...B, A_BODEGA: l.map(q => [q.x, q.z]) }); }
export const fichaDe = t => BARCOS[t] || BARCOS.cuter;
