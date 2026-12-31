// Kinhold 2 — lo que hace falta saber de cada barco para dibujarlo: dónde se pone cada cámara, cada mano y cada marca. Los puestos y el suelo
// están en su ficha (logica/barcos.js). Un barco nuevo: su aparejo, sus modelos y una entrada aquí.
import { BARCOS } from '../logica/barcos.js'; import { crearAparejo as aparejoCuter } from './aparejo.js'; import { crearAparejo as aparejoBalandra } from './aparejo_balandra.js';
const C = BARCOS.cuter, B = BARCOS.balandra, CM = C.M, BM = B.M, FAR = Object.keys(BM.faroles), L = BM.timon.punta - BM.timon.pie, U = [0, 1, 0], ej = [0, Math.cos(BM.timon.in_), -Math.sin(BM.timon.in_)];
export const VISTA = {
  cuter: { F: C, proa: 7.9, popa: -8.1, medio: 2.35, casco: CM, modelos: ['cuter', 'cuter_medio', 'cuter_ligero', 'cuter_lejos'], aparejo: aparejoCuter, faroles: ['farolA', 'farolB', 'farolC'], piezas: [], CORN: { popa: CM.amarras[0], proa: CM.amarras[1] },
    // cómo flota: dónde se miden las olas y cuánto tarda en responder
    olas: [-7, -3.5, 0, 3.5, 7], oq: 122.5, bq: [2.3, 1.5, 4, 9.2], tau: [.75, .95, 1.25], bota: .80,
    // el pico: alto del eje, lo que sube y lo que sale, y a qué altura de la botavara se recoge
    pico: { ty: 9.35, y: 3.4, z: 5.9, a: .34, yb: 3.571, b: .47 },
    cana: { eje: U, L: 2.15, mano: 2.05, y: 2.75, pie: -8.42 }, atada: (tx, tz, sg) => [[tx - .05 * sg, 2.72, tz + .03], [tx + .07 * sg, 2.64, tz], [tx + .02 * sg, 2.76, tz - .05], [tx + .10 * sg, 2.68, tz + .01], [sg * 1.2, 2.50, tz - .1], [sg * 1.92, 2.48, -6.5], [sg * 1.98, 2.56, -6.42]],
    // por dónde se ve el cielo desde abajo: las escotillas
    huecoX: .62, huecos: [[-2.4, .05], [9, 9], [9, 9]], bajadoCam: p => p.nivel !== 'cubierta' && (p.nivel === 'sollado' || p.z > -1.35),
    carta: [.03, C.YP + .784, -4.89], cartaMesa: null, sentina: [-6.8, 5.95, .02, .62, .012], portal: [2.52, 1.92, 2.32, -3.06, -2.04], YR: C.cubiertaY(0, 1.9) + .68, ZR: 1.58, driza0: 7.92, driza1: [4.6, 1.42],
    marca: { carga: { x: 1.45, z: .46, y: .7 }, escala: { x: 0, z: -1.9, y: 2.9 }, sube: { x: 0, z: -.5, y: 1.2 }, portalon: { x: -2.1, z: -2.55, y: 3.0 }, proa: { x: -1.6, z: 7.1, y: 3.7 }, popa: { x: -1.95, z: -7.4, y: 3.4 }, cabo: { x: -1.0, z: 6.9, y: 4.0 }, bomba: { x: .62, z: 1.95, y: 1.0 }, palo: { x: 0, z: 1.5, y: 3.2 }, cana: { x: 0, z: -6.2, y: 3.6 } },
    trinca: { plano: [1.5, .08, .47], reposo: [1.15, .5], mano: [1.25, 1.2], cam: [1.47, .47], mira: [1.26, .47] }, tiraX: 2.52, tiraZ: 1.47, foqY: [2.5, 3.35], mol: [-.46, -.33], mol0: [-.02],
    borda: [2.05, 2, .14, 2.06, 2.0, .085], bomba2: { z: 2, x: .1, min: 1.3, pone: 2.94 }, chimenea: [-1.55, 2.28, 2.45], chorro: 1.95, pez: .35, cabo: [.29, 2.835, 8.56],
    camPalo: [2.0, 3.0, -1.7, 3.35, 1.0, 1.5], camCobra: .85, camAncla: [-2.05, 1.85, 5.9], camBomba: [[-1.6, -.45, 1.32], [-1.35, -.3, 1.6]], camCana: 2.6, vela: 1.55, sombra: 19,
    farolPopa: [-1.42, 3.2, -8.5], bitacora: [0, 2.45, -5.25], lumbre: [[0, .72, -4.30, 1.15], [1.50, .66, .68, 1.05], [-.72, -.10, 3.32, 1.25, 1]], suelo: 0,
    pisa: v => (x, z) => Math.abs(x) < .6 ? C.peldano(z) : v, enPeldanos: p => p.nivel === 'escala', sueloDebajo: () => C.YP, za: -99 },
  balandra: { F: B, proa: 10.3, popa: -10.7, medio: 2.95, casco: BM, modelos: ['balandra', 'balandra_medio', 'balandra_ligero', 'balandra_lejos'], aparejo: aparejoBalandra, faroles: FAR, piezas: [0, 1, 2, 3, 4, 5].map(i => 'canon' + i), CORN: { popa: BM.amarras[0], proa: BM.amarras[1] },
    olas: [-9, -4.5, 0, 4.5, 9], oq: 202.5, bq: [3, 2, 5, 12], tau: [.9, 1.15, 1.5], bota: .55, pico: { ty: 12.55, y: 4.45, z: 8.05, a: .76, yb: 4.30, b: .56 },
    cana: { eje: ej, L: L - .12, mano: L - .22, y: BM.timon.alto - .09, pie: BM.timon.pie }, atada: (tx, tz, sg, A = BM.atadura) => [[tx - .05 * sg, 3.92, tz + .03], [tx + .07 * sg, 3.82, tz], [tx + .02 * sg, 3.95, tz - .05], [tx + .10 * sg, 3.86, tz + .01], [sg * 1.7, 3.62, tz - .02], [sg * (A[0] - .07), A[1] - .06, A[2] - .07], [sg * A[0], A[1] + .02, A[2]]],
    huecoX: .52, huecos: [[-3.95, -1.85], [4.9, 5.9], [-6.7, -5.35]], bajadoCam: p => B.bajado(p) > .42,
    carta: [.03, BM.pisoCamara + .784, -8.59], cartaMesa: { x: 0, z: -8.0, a: 1.05 }, sentina: [BM.za + .05, 8.0, .11, .74, .13], portal: [BM.portal[0], BM.portal[1], BM.portal[2], BM.portal[3] - BM.portal[4], BM.portal[3] + BM.portal[4]], YR: B.cubiertaY(0, 3.1) + .68, ZR: 2.78, driza0: 13.42 - (B.cubiertaY(0, 3.1) + .68), driza1: [6.4, 1.50],
    marca: { carga: { x: -.71, z: .45, y: .6 }, escala: { x: 0, z: -3.6, y: 3.0 }, sube: { x: 0, z: -2.0, y: 1.3 }, portalon: { x: -2.7, z: -1.62, y: 3.1 }, proa: { x: -2.5, z: 7.7, y: 3.8 }, popa: { x: -2.3, z: -9.5, y: 4.4 }, cabo: { x: -2.0, z: 7.3, y: 4.1 }, bomba: { x: .62, z: 2.6, y: 1.0 }, palo: { x: 0, z: 2.7, y: 3.4 }, cana: { x: 0, z: -8.8, y: 4.7 } },
    trinca: { plano: [-.71, .15, .45], reposo: [-1.05, .48], mano: [-.95, -1.0], cam: [-.73, .45], mira: [-.94, .45] }, tiraX: 2.65, tiraZ: 2.67, foqY: [2.9, 3.25], mol: [-.74, -.67],
    borda: [3.28, 3.2, .16, 3.30, 3.2, .115], bomba2: { z: 2.6, x: 1.25, min: 2.6, pone: 3.62 }, chimenea: [BM.chimenea[0], BM.chimenea[1] + .14, BM.chimenea[2]], chorro: BM.palanca[2] + .17, pez: BM.palanca[2] + .1 - B.BOMBA.z, cabo: [.30, 3.06, 10.86],
    camPalo: [2.1, 3.3, -.7, 3.6, 1.2, 2.7], camCobra: .55, camAncla: [2.3, 3.7, 7.75], camAnclaV: [2.3, 2.9, 7.5, -.75], camBomba: [[2.55, .45, 1.95], [2.35, .75, 2.3]], camCana: 2.9, vela: 2.35, sombra: 25,
    farolPopa: BM.popa[1], bitacora: [BM.bitacora[0], BM.bitacora[1] - .1, BM.bitacora[2]], lumbre: [...Object.values(BM.faroles).map(q => [q[0], q[1], q[2], 1.25]), [BM.fogon[0] - .62, .05, BM.fogon[1], 1.35, 1]], suelo: .067,
    pisa: (v, n) => (x, z) => B.pisada(x, z, n), enPeldanos: p => B.enPeldanos(p), sueloDebajo: p => B.sueloDebajo(p), za: BM.za } };
