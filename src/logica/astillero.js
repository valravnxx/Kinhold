// Kinhold 2 — los trabajos del astillero (lógica pura): qué faenas hay en cada puerto, dónde está el maestro que las da y dónde se hacen, cuánto se paga y qué se comprueba.
// valravnx, 1 ene 2027: labrar la costilla, poner la tabla y calafatear, aprobadas las tres; en El Carenero, todas; en Puerto Aldaba, la costilla. Se cobra por pieza.
// Siempre hay trabajo; si la pieza es para un barco encargado (obra.js) se cobra más (valravnx, 1 ene, 11:47). LA PAGA, nivelada con los viajes (valravnx, 1 ene, 14:03): unos 4 reales el minuto, algo menos que navegando en cúter. La costilla sale de 1 min 54 s medidos a valravnx; la tabla y el calafateado, calculados, a falta de saber cuánto tarda una persona.
import { PUERTOS, YM } from './puertos.js'; import { nuevaPieza, golpea, L as LARGO, N as PUNTOS } from './talla.js';
export const PAGA_PIEZA = { costilla: 8, tabla: 6, calafate: 10 }, SIN_ENCARGO = { costilla: 5, tabla: 4, calafate: 7 };
export const FAENAS = { costilla: 'Labrar la costilla', tabla: 'Poner la tabla', calafate: 'Calafatear' };
// maestro: dónde atiende. banco: dónde están los caballetes de labrar. grada: el centro del casco en el que se trabaja
export const ASTILLEROS = [
  { id: 'A', nombre: 'Varadero', faenas: ['costilla'], maestro: { x: 43.3, z: -8.0, giro: .9 }, banco: { x: 43.5, z: -5.2, ry: 0 } },
  { id: 'C', nombre: 'Grada', faenas: ['costilla', 'tabla', 'calafate'], maestro: { x: 26.3, z: -17.4, giro: -1.3 }, banco: { x: 25.2, z: -19.8, ry: Math.PI }, grada: { x: 34, z: -10.3, ry: Math.PI } }]
  .map(a => ({ ...a, puerto: PUERTOS.findIndex(p => p.id === a.id) }));
export const astilleroDe = p => ASTILLEROS.find(a => a.puerto === p) || null, CERCA_MAESTRO = 2.6;
// AGUANTA: lo que se guarda el sitio. POR_HORA: piezas que se pagan en una hora; jugando sin parar salen unas treinta. MINIMO: más deprisa que esto no se puede, segundos
export const AGUANTA = 1200, POR_HORA = 40, MINIMO = { costilla: 18, tabla: 12, calafate: 20 }, PERDIDAS = 40;
// la semilla de cada madera que traen: si se echa a perder una, la siguiente es otra
export const semDe = (sem, k) => (sem + k * 7919) >>> 0;
// los golpes se mandan en enteros: dónde (milímetros), hacia dónde y con qué fuerza (centésimas). El navegador los da ya redondeados, para que salga lo mismo aquí
export const redondo = (x, d, p) => [Math.round(Math.max(0, Math.min(LARGO, x)) * 1000), d > 0 ? 1 : -1, Math.round(Math.max(0, Math.min(1, p)) * 100)];
/** se repite la costilla golpe a golpe: dice si con eso queda labrada de verdad */
export function repiteCostilla(tipo, sem, facil, g) { if (!Array.isArray(g) || g.length < 3 || g.length > 400) return null; const W = nuevaPieza(tipo, sem, facil);
  for (const q of g) { if (!Array.isArray(q) || q.length !== 3) return null; const [x, d, p] = q; if (!Number.isInteger(x) || x < 0 || x > LARGO * 1000 || (d !== 1 && d !== -1) || !Number.isInteger(p) || p < 0 || p > 100) return null; golpea(W, x / 1000, d, p / 100); if (W.fuera > .0445 || W.mellas > 3) return null; }
  return W.pend * (PUNTOS + 1) <= 4.5 ? W : null; }   // las cuentas de dos navegadores pueden bailar en la última cifra: se deja un punto de holgura
export const DeAstillero = {
  enAstillero(j) { const p = this.puertoDe(j), a = p < 0 ? null : astilleroDe(p); return a && this.cerca(j, a.maestro, CERCA_MAESTRO + .4) && Math.abs(this.altoDe(j) - YM - PUERTOS[p].pueblo.alt(a.maestro.x, a.maestro.z)) < 1.5 ? a : null; },
  // lo que ha cobrado cada uno en la última hora. Va por cuenta, no por conexión: salir y volver a entrar no lo borra
  cuentaAst(j) { const k = j.clave || j.id, M = this.astM ||= new Map(); let q = M.get(k); if (!q) M.set(k, q = { h: [], n: {}, u: {} }); q.h = q.h.filter(t => this.hora - t < 3600); return q; },
  m_astillero(j, m) { const no = t => { j.ob = null; this.a(j, { tipo: 'astillero', v: 'no', t }); };
    if (m.v === 'deja') { j.ob = null; return; }
    if (m.v === 'empieza') { const a = this.enAstillero(j); if (!a) return no('Acércate al maestro del astillero.'); if (typeof m.f !== 'string' || !a.faenas.includes(m.f)) return no('Ese trabajo aquí no lo hay.'); if (j.carga) return no('Con las manos ocupadas no puedes.');
      if (j.fa || j.ap || j.tiro != null || this.dados?.sitio(j) >= 0 || this.duelo?.sitio(j) >= 0 || this.hora < (j.caido || 0) || this.hora < (j.pasa || 0)) return no('Ahora no puedes.'); const q = this.cuentaAst(j); if (q.h.length >= POR_HORA) return no('Por ahora no queda madera preparada. Vuelve dentro de un rato.');
      const u = q.u[m.f], tipo = u === undefined ? 0 : (u + 1 + (Math.random() < .5 ? 0 : 1)) % 3, facil = m.f === 'costilla' && !q.n.costilla; q.u[m.f] = tipo; j.ob = { f: m.f, sem: 1 + Math.floor(Math.random() * 1e9), tipo, facil, t0: this.hora, p: a.puerto }; return this.a(j, { tipo: 'astillero', v: 'empieza', f: m.f, sem: j.ob.sem, t: tipo, facil }); }
    if (m.v !== 'hecho') return; const o = j.ob; if (!o) return; j.ob = null; const a = this.enAstillero(j), t = this.hora - o.t0; if (!a || a.puerto !== o.p || t > AGUANTA) return no('Te has alejado, y esa pieza la ha acabado otro.');
    let mal = t < MINIMO[o.f]; if (!mal && o.f === 'costilla') { const k = m.k; mal = !Number.isInteger(k) || k < 0 || k > PERDIDAS || t < 10 + (Array.isArray(m.g) ? m.g.length * .35 : 0) || !repiteCostilla(o.tipo, semDe(o.sem, k), o.facil, m.g); } if (mal) { this.sospecha(j, 'astillero'); return no('Esa pieza no ha valido. Prueba otra vez.'); }
    const enc = this.piezaObra(a.puerto, o.f), c = (enc ? PAGA_PIEZA : SIN_ENCARGO)[o.f], q = this.cuentaAst(j); q.h.push(this.hora); q.n[o.f] = (q.n[o.f] || 0) + 1; j.reales += c; this.guardaJ(j); this.a(j, { tipo: 'astillero', v: 'cobra', f: o.f, c, enc, reales: j.reales }); } };
