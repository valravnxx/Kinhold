// Kinhold 2 — los trabajos del tablón (lógica pura): qué se ofrece en cada puerto, qué tareas lleva y cuánto se paga por cada una.
// Nadie tiene barco propio. Se coge un trabajo, se embarca en un cúter de la casa y se cobra por embarcar y por lo que se hace.
// Para añadir un tipo de trabajo o una tarea de otro barco o de otro minijuego: una línea en TIPOS o en PAGA, y llamar a nave.hecha(tarea, quién).
import { PUERTOS, bocaDe } from './puertos.js';
export const PLAZAS = 4, BARRILES = 4, OFERTAS = 3, REPONE = 45;
// reales por cada vez que se hace la tarea
export const PAGA = { carga: 5, trinca: 10, amarra: 6, mayor: 12, cana: 12, bomba: 10, cabo: 10, descarga: 5 };
// cada tipo: lo que se cobra por embarcar y cuántas veces se paga cada tarea
export const TIPOS = {
  carga: { base: 26, tareas: { carga: 4, trinca: 1, amarra: 1, mayor: 1, cana: 1, bomba: 1, cabo: 1, descarga: 4 } },
  mano: { base: 34, tareas: { trinca: 1, amarra: 1, mayor: 1, cana: 1, bomba: 1, cabo: 1 }, barriles: true },
  agua: { base: 38, tareas: { amarra: 1, mayor: 1, bomba: 3, cabo: 1 }, fuga: true } };
export const MERCANCIAS = [['aguardiente', 'brea', 'vino'], ['aceite', 'miel', 'pescado en salazón']];   // lo que se manda desde cada puerto
const BARCOS = ['La Gaviota', 'El Cormorán', 'Santa Lucía', 'La Golondrina', 'El Alcatraz', 'San Telmo', 'La Pardela', 'El Charrán', 'Santa Inés', 'La Sirena', 'El Vencejo', 'San Roque', 'La Tramontana', 'El Delfín', 'Buena Pesca', 'La Paloma', 'El Albatros', 'Santa Marta', 'La Marea', 'San Elmo', 'El Cernícalo', 'La Bonanza', 'Santa Clara', 'El Alción'];
export const total = t => t.base + Object.entries(t.tareas).reduce((s, [k, n]) => s + PAGA[k] * n, 0);
export class Tablon {
  constructor() { this.l = PUERTOS.map(() => []); this.sig = 1; this.espera = PUERTOS.map(() => -1); this.vuelta = PUERTOS.map(() => 0); PUERTOS.forEach((_, p) => { while (this.l[p].length < OFERTAS) this.pone(p, []); }); }
  // siempre hay uno de cada tipo; el que falta es el que sale
  pone(p, usados) { const tipo = Object.keys(TIPOS).find(k => !this.l[p].some(o => o.tipo === k)) || 'carga', T = TIPOS[tipo], i = this.sig++, no = new Set([...usados, ...this.l.flat().map(o => o.barco)]), M = MERCANCIAS[p], que = tipo === 'agua' ? null : M[(this.vuelta[p]++) % M.length]; let b = (i * 7) % BARCOS.length; for (let k = 0; k < BARCOS.length && no.has(BARCOS[b]); k++) b = (b + 1) % BARCOS.length; this.l[p].push({ id: 't' + i, tipo, que, barco: BARCOS[b], de: p, a: (p + 1) % PUERTOS.length, base: T.base, tareas: { ...T.tareas } }); }
  quita(id, hora) { for (let p = 0; p < this.l.length; p++) { const k = this.l[p].findIndex(o => o.id === id); if (k < 0) continue; if (this.espera[p] < 0) this.espera[p] = hora + REPONE; return this.l[p].splice(k, 1)[0]; } return null; }
  // un trabajo dejado antes de salir deja su sitio a otro igual
  vuelve(p, usados) { if (this.l[p].length < OFERTAS) this.pone(p, usados); if (this.l[p].length >= OFERTAS) this.espera[p] = -1; }
  // repone de uno en uno; dice en qué puertos ha cambiado
  paso(hora, usados) { const c = []; for (let p = 0; p < this.l.length; p++) { if (this.espera[p] < 0 || hora < this.espera[p]) continue; this.pone(p, usados); this.espera[p] = this.l[p].length < OFERTAS ? hora + REPONE : -1; c.push(p); } return c; }
}
// por dónde lleva Mateo el barco de un puerto a otro: por aguas limpias (lo comprueba la prueba del mundo)
const PASOS = { '0-1': [{ x: -6600, z: -7600 }, { x: -3900, z: -7300 }] };
export const rutaEntre = (a, b) => [...(PASOS[a + '-' + b] || [...(PASOS[b + '-' + a] || [])].reverse()), { ...bocaDe(b), puerto: b }];
