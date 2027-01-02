// Kinhold 2 — el equipo (lógica pura): lo que se compra una vez y se usa con las manos. Hoy, la caña y el catalejo (valravnx, 2 ene 2027: «como equipación, más que objetos»).
// Se compra en las tiendas de objetos, no sale solo por acercarse a un sitio, y se coge, se guarda y se enseña o no desde el menú de equipo. La ropa y el sable van aparte (tienda.js, aspecto.js).
// Lo que se guarda de cada uno: j.eq = { cana: 1, catalejo: 0 }; 1, a la vista cuando no se usa; 0, escondido. En la mano, una sola cosa: j.mn. PRECIOS Y TIENDAS: PROPUESTA DE CLAUDE, sin aprobar.
import { PUERTOS, YM } from './puertos.js'; import { enAgua } from './nado.js'; import { esBote } from './bote.js';
export const COSAS = { cana: { nombre: 'Caña de pescar', precio: 240 }, catalejo: { nombre: 'Catalejo', precio: 1200 } };
// quien vende objetos: la casa, lo que tiene y dónde se pone uno para comprar (medidas de la casa). Quien atiende sale de arte/pueblo/vecinos.mjs
export const TIENDAS_OBJ = [{ id: 'A', casa: 'abaceria', nombre: 'Abacería', vende: ['cana', 'catalejo'], ante: [-1.0, -2.25] }].map(t => { const puerto = PUERTOS.findIndex(p => p.id === t.id), c = PUERTOS[puerto].pueblo.CASAS.find(c => c.c === t.casa), [a, b] = t.ante; return { ...t, puerto, x: c.x + a * c.co + b * c.si, z: c.z - a * c.si + b * c.co, y: c.y, giro: c.ry }; });
export const tiendaObjDe = p => TIENDAS_OBJ.find(t => t.puerto === p) || null, LEJOS_OBJ = 2.1;
const hay = q => typeof q === 'string' && Object.hasOwn(COSAS, q);
/** de lo guardado, solo lo que vale */
export const limpiaEquipo = e => { const o = {}; if (e && typeof e === 'object') for (const q in COSAS) if (Object.hasOwn(e, q)) o[q] = e[q] ? 1 : 0; return o; };
export const DeEquipo = {
  // lo que ven los demás: qué lleva en la mano y qué lleva a la vista
  vistaEq(j) { const ev = Object.keys(j.eq || {}).filter(q => j.eq[q] && q !== j.mn); return { ...(j.mn ? { mn: j.mn } : {}), ...(j.mn === 'catalejo' && j.mi ? { mi: 1 } : {}), ...(ev.length ? { ev } : {}) }; },
  diceEq(j, mas) { if (j.mn !== 'catalejo') j.mi = 0; this.todos({ tipo: 'equipo', id: j.id, ...this.vistaEq(j) }, j); this.a(j, { tipo: 'equipo', id: j.id, eq: j.eq, mn: j.mn || null, ...mas }); },
  // con las manos en otra cosa no se puede llevar nada
  ocupadasEq(j) { return j.carga !== null && j.carga !== undefined || !!j.fa || !!j.ap || j.tiro != null || !!j.abatido || enAgua(j) || esBote(j.marco) || this.enDuelo(j) || this.dados?.sitio(j) >= 0 || !!this.pulsos?.en(j) || !!this.cartas?.en(j) || !!j.asm || !!j.band || !!j.ja || this.hora < (j.caido || 0); },
  cuidaEq() { for (const j of this.gente.values()) if (j.mn && this.ocupadasEq(j)) { j.mn = null; if (j.pc) this.dejaCana(j); this.diceEq(j); } },
  m_equipo(j, m) { const no = t => this.a(j, { tipo: 'equipo', no: t }); if (!hay(m.q) && !(m.v === 'mano' && m.q === null)) return no('Eso no lo hay.');
    if (m.v === 'compra') { const p = this.puertoDe(j), t = p < 0 ? null : tiendaObjDe(p); if (!t || !this.cerca(j, t, LEJOS_OBJ) || this.altoDe(j) > YM + t.y + 1.5) return no('Acércate al mostrador.'); if (!t.vende.includes(m.q)) return no('Eso aquí no se vende.'); if (j.carga !== null) return no('Con las manos ocupadas no puedes.'); if (Object.hasOwn(j.eq, m.q)) return no('Eso ya lo tienes.'); const c = COSAS[m.q].precio; if (j.reales < c) return no('No te llega el dinero.'); j.reales -= c; j.eq = { ...j.eq, [m.q]: 0 }; this.guardaJ(j); return this.diceEq(j, { compra: m.q, reales: j.reales }); }
    if (m.v === 'mano') { if (j.pc) return; if (m.q === null) { if (!j.mn) return; j.mn = null; return this.diceEq(j); } if (!Object.hasOwn(j.eq, m.q)) return no('Eso no lo tienes.'); if (j.mn === m.q) return; if (this.ocupadasEq(j) || j.ob) return no('Con las manos ocupadas no puedes.'); j.mn = m.q; return this.diceEq(j); }
    // se lo ha llevado al ojo, o lo ha bajado
    if (m.v === 'mira') { const si = m.q === 'catalejo' && j.mn === 'catalejo' && m.si ? 1 : 0; if ((j.mi || 0) === si || si && this.ocupadasEq(j)) return; j.mi = si; return this.todos({ tipo: 'equipo', id: j.id, ...this.vistaEq(j) }, j); }
    if (m.v === 've') { if (!Object.hasOwn(j.eq, m.q)) return no('Eso no lo tienes.'); const si = m.si ? 1 : 0; if (j.eq[m.q] === si) return; j.eq = { ...j.eq, [m.q]: si }; this.guardaJ(j); this.diceEq(j); } } };
