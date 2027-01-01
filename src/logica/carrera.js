// Kinhold 2 — la carrera de cada marinero (lógica pura): viajes cumplidos, incidentes y cuánto arrima el hombro. De ahí salen el prestigio y la paga.
// No puntúa la habilidad en ninguna faena (valravnx, 31 dic, 17:26). Todo lo que se puede ajustar está en AJUSTE. Se guarda tal cual, en JSON.
import { PAGA, TIPOS } from './trabajos.js';
// gana: prestigio de un viaje bien trabajado en cada barco. flojo: lo que baja ir mirando. cortes: viajes seguidos sin conexión que se perdonan. mitad: con hacer esta parte de las faenas libres, se ha cumplido; por debajo de «vago», ha ido mirando
export const AJUSTE = { gana: { cuter: 4, balandra: 6, urca: 9, bergantin: 10, fragata: 12 }, mitad: .5, vago: .25, deja: 12, flojo: 3, cortes: 2, parte: .5, salvado: .3 };
// los puestos: desde qué prestigio
export const PUESTOS = [['grumete', 0], ['marinero', 30], ['timonel', 90], ['contramaestre', 220], ['patron', 450]];
// los incidentes. cuesta: reales, si es fijo; los de carga cuestan parte de lo que valía la pieza. p: prestigio
export const INCIDENTES = { golpe: { cuesta: 6, p: 1 }, tumba: { cuesta: 4, p: 1 }, suelta: { grave: true, p: 6 }, rota: { grave: true, p: 6 }, borda: { grave: true, p: 8 } };
export const TIPO_DE = { cuter: 'carga', balandra: 'balandra', urca: 'urca', bergantin: 'bergantin', fragata: 'fragata' }, faenasDe = b => TIPOS[TIPO_DE[b]].tareas;
export const nueva = () => ({ p: { es: 0 }, viajes: 0, ganado: 0, barcos: {}, patrones: {}, faenas: {}, menores: 0, graves: 0, limpios: 0, sinGrave: 0, flojos: 0, cortes: 0, dejados: 0, rescates: 0, de: [0, 0], hazanas: {} });
export const puestoDe = p => { let i = 0; while (i < PUESTOS.length - 1 && p >= PUESTOS[i + 1][1]) i++; return i; };
// quien ya jugaba antes de que se contara: se le reconocen los viajes como si los hubiera hecho en el cúter
export function deAntes(viajes) { const c = nueva(); c.viajes = viajes || 0; c.p.es = c.viajes * AJUSTE.gana.cuter; if (c.viajes) c.hazanas.primero = 1; if (c.viajes >= 50) c.hazanas.cincuenta = 50; return c; }
// En cualquier barco se embarca con cualquier prestigio; lo que lo pide son las faenas avanzadas, y solo en los barcos grandes (valravnx, 1 ene, 7:28). En el cúter y la balandra se aprende: ahí, todas.
// Lo que no está aquí lo hace cualquiera: fregar, cargar y descargar, la bomba, las amarras, el cabo de proa, la carreta, levar y el bote
export const GRANDES = new Set(['urca', 'bergantin', 'fragata']), AVANZADAS = { mayor: 'marinero', braza: 'marinero', trinca: 'marinero', aparejo: 'marinero', ancla: 'marinero', cana: 'timonel' }, desde = p => PUESTOS.find(q => q[0] === p)[1];
// qué le falta para hacer esa faena en ese barco: null, o el puesto que pide y los puntos que faltan
export function leFalta(c, barco, k) { const p = GRANDES.has(barco) && Object.hasOwn(AVANZADAS, k) ? AVANZADAS[k] : null, f = p ? desde(p) - c.p.es : 0; return f > 0 ? { puesto: p, puntos: f } : null; }
// a quien lleva dos viajes sin dar golpe, media paga por embarcar
export const aMedias = c => c.flojos >= 2;
const suma = o => Object.values(o).reduce((a, b) => a + b, 0);
// v: { barco, patron, base, tareas: { faena: cuántas había }, hechas: { faena: veces }, otros: faenas que hizo otro jugador, vetadas: las que nadie hizo y a él no le dejaban hacer, inc: [{ k, vale, salvado }], deja, corte: no estaba conectado, antes: se fue sin llegar a salir }
export function cierra(c0, v) {
  const c = JSON.parse(JSON.stringify(c0)), A = AJUSTE, T = { base: v.base ?? TIPOS[TIPO_DE[v.barco]].base, tareas: v.tareas || TIPOS[TIPO_DE[v.barco]].tareas }, l = [], total = suma(T.tareas), hechas = {}; for (const k in T.tareas) { const n = Math.min(T.tareas[k], v.hechas[k] || 0); if (n) hechas[k] = n; } const limpias = Math.floor((v.fregado || 0) + .05) /* cada zona fregada en el viaje es una faena más */, mias = suma(hechas) + limpias, libres = Math.max(0, total - (v.otros || 0) - (v.vetadas || 0));
  // el hombro: de lo que quedaba por hacer, qué parte. Si los compañeros lo hicieron todo antes, nadie es un vago
  const hombro = libres ? Math.min(1, mias / libres) : null, media = aMedias(c0), antes = c.p.es, pAntes = puestoDe(antes);
  // lo que salió mal cuenta igual si luego deja el barco
  let quita = 0, pMe = 0, pGr = 0, me = 0, gr = 0; const malas = []; for (const i of v.inc || []) { const I = INCIDENTES[i.k], salvado = I.grave && i.salvado, valor = Math.round((i.vale || 0) * A.parte), n = salvado ? Math.max(INCIDENTES.golpe.cuesta, Math.round(valor * A.salvado)) : I.grave ? valor : I.cuesta; malas.push([i.k, 1, -n, !!salvado]); quita += n; if (I.grave && !salvado) { gr++; pGr += I.p; } else { me++; pMe += 1; } if (salvado) c.rescates++; }
  c.menores += me; c.graves += gr; if (gr) c.sinGrave = 0;
  // se va sin salir: no es un viaje, pero lo que ha roto, roto está
  if (v.antes) { c.p.es = Math.max(0, antes - pMe - pGr); c.limpios = 0; return { c, r: { l: [], c: 0, antes, ahora: c.p.es, pAntes, pAhora: puestoDe(c.p.es), hombro, nuevas: [], tono: 'antes' } }; }
  if (v.deja) { c.p.es = Math.max(0, antes - A.deja - pGr); c.dejados++; c.limpios = 0; return { c, r: { deja: true, l: [], c: 0, antes, ahora: c.p.es, pAntes, pAhora: puestoDe(c.p.es), hombro, nuevas: [], tono: 'deja' } }; }
  if (!v.peon) l.push(['base', 1, media ? Math.round(T.base / 2) : T.base]); for (const k in hechas) l.push([k, hechas[k], hechas[k] * PAGA[k]]);
  const cobra = l.reduce((s, q) => s + q[2], 0); l.push(...malas);
  // con algo grave no se gana nada; los golpes, como mucho, se comen lo ganado
  const paga = Math.max(0, cobra - quita), poco = hombro !== null && hombro < A.vago, corte = poco && !!v.corte && c.cortes < A.cortes, vago = poco && !corte, cumple = hombro === null || poco ? 0 : Math.min(1, hombro / A.mitad), gana = gr ? 0 : Math.round(A.gana[GRANDES.has(v.barco) && leFalta(c0, v.barco, 'mayor') ? 'cuter' : v.barco] * cumple); c.cortes = corte ? c.cortes + 1 : 0; if (!corte) c.flojos = vago ? c.flojos + 1 : 0;
  c.p.es = Math.max(0, antes + gana - Math.min(gana, pMe) - pGr - (vago ? A.flojo : 0));
  c.viajes++; c.ganado += paga; c.barcos[v.barco] = (c.barcos[v.barco] || 0) + 1; if (v.patron) c.patrones[v.patron] = (c.patrones[v.patron] || 0) + 1; for (const k in hechas) c.faenas[k] = (c.faenas[k] || 0) + hechas[k];
  c.limpios = me + gr ? 0 : c.limpios + (poco ? 0 : 1); if (!gr) c.sinGrave++; if (!corte) c.de = [c.de[0] + Math.min(mias, Math.max(libres, suma(hechas))), c.de[1] + libres];
  const pAhora = puestoDe(c.p.es), nuevas = []; for (const [k, si] of HAZANAS) if (!c.hazanas[k] && si(c, { todas: suma(hechas) === total, me, gr, salvados: (v.inc || []).some(i => i.salvado) })) { c.hazanas[k] = c.viajes; nuevas.push(k); }
  return { c, r: { l, c: paga, quita, antes, ahora: c.p.es, pAntes, pAhora, hombro, nuevas, media, me, gr, tono: gr ? 'grave' : vago ? c.flojos >= 2 ? 'vago2' : 'vago' : corte ? 'corte' : me ? (v.inc || []).some(i => i.salvado) ? 'rescate' : (v.inc || []).every(i => i.k === 'tumba') ? 'tumba' : 'golpes' : hombro === null ? 'nada' : hombro !== null && hombro < A.mitad ? 'justo' : 'bien' } };
}
// lo que se queda para siempre, aunque baje el prestigio
export const HAZANAS = [['primero', c => c.viajes >= 1], ['limpios10', c => c.limpios >= 10], ['todas', (c, r) => r.todas], ['rescate', (c, r) => r.salvados], ['tres', c => ['balandra', 'urca', 'bergantin'].every(b => c.barcos[b])], ['cincuenta', c => c.viajes >= 50]];
// lo que ven los demás: lo mismo, sin el dinero
export function publica(c) { const o = { ...c }; delete o.ganado; return o; }
