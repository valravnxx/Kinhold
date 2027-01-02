// Kinhold 2 — pescar con caña, por libre (lógica pura; valravnx, 1 y 2 ene 2027): una afición, no una obligación. Aquí, los pescaderos, lo que comprueba el servidor, la cesta, el cuaderno y la venta.
// Cómo pica, pelea y se cansa cada pez está en cana_pesca.js, y eso corre en el navegador; el servidor da la semilla (de ella sale lo que pesa cada pez), mira que se tarde lo que se tiene que tardar,
// que el cebo cuadre y que quepa, y apunta. La caña se compra (equipo.js) y solo se pesca con ella en la mano. PRECIOS, TOPES Y TIEMPOS: PROPUESTA DE CLAUDE, sin aprobar.
import { PUERTOS } from './puertos.js'; import { PEZ, libras } from './cana_pesca.js'; import { sitioPesa } from './pesca.js';
// los pescaderos: dónde están las rocas (x, z, giro: de las medidas de las rocas a las del puerto) y dónde se está de pie para ponerse a pescar
export const SITIOS = [{ id: 'lapas', nombre: 'La punta de las lapas', puerto: 0, x: -86, z: 18, giro: Math.PI, ante: { x: -86.2, z: 12.2 }, peces: ['lisa', 'vieja', 'robalo'] }];
export const CERCA_ROCAS = 5.5, sitioCana = (p, q) => SITIOS.find(s => s.puerto === p && Math.hypot(s.ante.x - q.x, s.ante.z - q.z) < CERCA_ROCAS) || null;
export const deRocas = (s, x, z) => { const c = Math.cos(s.giro), n = Math.sin(s.giro); return { x: s.x + x * c + z * n, z: s.z - x * n + z * c }; };
// CABEN: peces en la cesta. VIVAS: lisas en el balde. TARDA: lo menos que se tarda en sacar cada uno, en segundos, desde que se saca el anterior. REAL: reales por libra
export const CABEN = 10, VIVAS = 2, TARDA = { lisa: 7, vieja: 9, robalo: 16 }, REAL = { lisa: 1.5, vieja: 2, robalo: 1.5 };
export const valeCesta = l => l.reduce((s, [q, lb]) => s + Math.max(1, Math.round(lb * REAL[q])), 0);
const nuevoCuaderno = () => ({ v: 0, c: [], h: {} });
/** lo guardado, limpio: v, lisas vivas; c, la cesta [pez, libras]; h, el cuaderno { pez: [cuántos, el mejor] }, con 0 cuántos si solo se ha visto */
export const limpiaPesca = o => { const n = nuevoCuaderno(); if (!o || typeof o !== 'object') return n; n.v = Math.max(0, Math.min(VIVAS, o.v | 0)); if (Array.isArray(o.c)) n.c = o.c.filter(q => Array.isArray(q) && Object.hasOwn(PEZ, q[0]) && q[1] > 0 && q[1] < 400).slice(0, CABEN); for (const q in PEZ) { const h = o.h && Object.hasOwn(o.h, q) ? o.h[q] : null; if (Array.isArray(h)) n.h[q] = [Math.max(0, h[0] | 0), Math.max(0, +h[1] || 0)]; } return n; };
// los mensajes son «pescacana»: «cana» es la del timón
export const DeCana = {
  dejaCana(j) { if (!j.pc) return; j.pc = null; this.a(j, { tipo: 'pescacana', v: 'fuera' }); this.todos({ tipo: 'pescacana', v: 'nada', id: j.id }, j); },
  m_pescacana(j, m) { const no = t => this.a(j, { tipo: 'pescacana', v: 'no', t });
    if (m.v === 'empieza') { if (j.pc) return; const p = this.puertoDe(j), S = p < 0 || j.marco !== 'p' + p ? null : sitioCana(p, j); if (!S) return no('Acércate a las rocas.'); if (j.mn !== 'cana') return no('Coge antes la caña.'); if (this.ocupadasEq(j) || j.ob || this.hora < (j.pasa || 0)) return no('Ahora no puedes.');
      j.pc = { s: SITIOS.indexOf(S), sem: 1 + Math.floor(Math.random() * 2e9), t0: this.hora, t: this.hora, ya: new Set() }; return this.a(j, { tipo: 'pescacana', v: 'empieza', s: j.pc.s, sem: j.pc.sem, pe: j.pe }); }
    if (m.v === 'deja') return this.dejaCana(j);
    if (m.v === 'vende') { const p = this.puertoDe(j); if (j.pc || p < 0 || !PUERTOS[p].muelle2?.romana || !this.cerca(j, sitioPesa(PUERTOS[p]), 2.8)) return no('La pesca se vende en la romana.'); if (!j.pe.c.length) return no('La cesta está vacía.'); const c = valeCesta(j.pe.c), n = j.pe.c.length; j.reales += c; j.pe = { ...j.pe, c: [] }; this.guardaJ(j); return this.a(j, { tipo: 'pescacana', v: 'vendido', c, n, reales: j.reales, pe: j.pe }); }
    const s = j.pc; if (!s) return;
    // cómo está, para que lo vean los demás: dónde pisa, cómo lleva la caña y dónde tiene el hilo. Solo números, y pocos
    if (m.v === 've') { const d = m.d; if (!Array.isArray(d) || d.length !== 10 || !d.every(x => typeof x === 'number' && Number.isFinite(x) && Math.abs(x) < 1000) || this.hora < (s.ve || 0)) return; s.ve = this.hora + .12; return this.todos({ tipo: 'pescacana', v: 've', id: j.id, s: s.s, d: d.map(x => Math.round(x * 100) / 100) }, j); }
    if (!Object.hasOwn(PEZ, m.q) || typeof m.q !== 'string') return; const q = m.q, h = j.pe.h;
    if (m.v === 'visto') { if (h[q]) return; j.pe = { ...j.pe, h: { ...h, [q]: [0, 0] } }; this.guardaJ(j); return this.a(j, { tipo: 'pescacana', v: 'hoja', pe: j.pe }); }
    // ha gastado una lisa viva de cebo
    if (m.v === 'cebo') { if (q !== 'lisa') return; /* la quita del anzuelo, viva, y vuelve al balde */ if (m.vuelve) { if (s.viva === undefined) return; s.viva = undefined; j.pe = { ...j.pe, v: Math.min(VIVAS, j.pe.v + 1) }; this.guardaJ(j); return; } if (j.pe.v < 1) return no('El balde está vacío.'); j.pe = { ...j.pe, v: j.pe.v - 1 }; s.viva = this.hora; this.guardaJ(j); return; }
    if (m.v !== 'pesca') return; const n = m.n, mal = t => { this.sospecha(j, 'pescacana'); this.a(j, { tipo: 'pescacana', v: 'hoja', pe: j.pe }); return no(t); };
    if (!Number.isInteger(n) || n < 0 || n >= PEZ[q].n + 2 + (this.hora - s.t0) / 6 || s.ya.has(q + n)) return mal('Ese pez no ha valido.'); if (this.hora - s.t < TARDA[q] - .5) return mal('Ese pez no ha valido.'); if (q === 'robalo' && s.viva === undefined) return mal('Ese pez no ha valido.'); if (q === 'robalo') s.viva = undefined;
    s.ya.add(q + n); s.t = this.hora; const lb = libras(s.sem, q, n), balde = q === 'lisa' && m.al === 'balde' && j.pe.v < VIVAS, llena = !balde && j.pe.c.length >= CABEN; j.pe = { v: j.pe.v + (balde ? 1 : 0), c: balde || llena ? j.pe.c : [...j.pe.c, [q, lb]], h: { ...h, [q]: [(h[q]?.[0] || 0) + 1, Math.max(h[q]?.[1] || 0, lb)] } }; this.guardaJ(j); this.a(j, { tipo: 'pescacana', v: 'hoja', pe: j.pe, ...(llena ? { llena: 1 } : {}) }); } };
