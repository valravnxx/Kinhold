// Kinhold 2 — los barcos de encargo (lógica pura): cuánto valen, cómo crecen en la grada y qué se hace hasta botarlos.
// Decidido por valravnx (31 dic 2026 y 1 ene 2027): se paga entero al pedirlo; lo construyen los jugadores, que entre todos cobran como mucho la mitad; los del astillero adelantan un poco
// cada día y en una semana está; en un puerto normal se hace uno y los demás esperan cola; sin prestigio se avisa, pero no se prohíbe. PRECIO y TIMONEL, PROVISIONALES. La moneda bajo el palo y
// soltar el último puntal son propuesta de Claude. Falta: navegar con él, el permiso de capitán (cuando exista la capital) y los fletes de madera.
import { PUESTOS } from './carrera.js'; import { limpiarTexto } from './charla.js';
export const PRECIO = { cuter: 9000 }, SEMANA = 7 * 86400, NOMBRE_MAX = 24, NOMBRE_MIN = 3, PIDE = 'timonel', PRESTIGIO = PUESTOS.find(q => q[0] === PIDE)[1];
// las piezas de un cúter, por orden. Con lo que se paga por cada una, aunque las hagan todas los jugadores suman 2.400: menos de la mitad, que es lo más que pueden llevarse
export const FASES = [['costilla', 100], ['tabla', 100], ['calafate', 100]], PIEZAS = FASES.reduce((s, f) => s + f[1], 0);
export const PUERTO_OBRA = 3, ESPERA_DUENO = 2 * 86400, DURA_BOTA = 14;   // El Carenero. ESPERA_DUENO: acabado y con otro en la cola, lo que se aguarda a quien lo encargó
export const faseDe = d => { for (const [f, n] of FASES) { if (d < n) return f; d -= n; } return 'lista'; };
// cuántas lleva de cada clase
export const llevaDe = d => Object.fromEntries(FASES.map(([f, n]) => { const k = Math.max(0, Math.min(n, d)); d -= n; return [f, k]; }));
export const limpiaBarco = t => { const s = limpiarTexto(t); if (!s) return null; const q = s.normalize('NFC').replace(/[^\p{L}\p{N} .'-]/gu, '').replace(/\s+/g, ' ').trim(); return q.length >= NOMBRE_MIN && q.length <= NOMBRE_MAX && /\p{L}{2}/u.test(q) ? q : null; };
export const hechas = (o, hora) => o.q ? Math.min(PIEZAS, o.n + Math.floor(Math.max(0, hora - o.q) / SEMANA * PIEZAS + 1e-6)) : 0;
// cuándo estará, como muy tarde, el que haga el puesto i de la cola; con i = cola.length, el que se pida ahora
export const plazo = (l, i, hora) => { let t = hora; for (let k = 0; k <= i; k++) { const o = l[k]; t += o && o.q ? (PIEZAS - hechas(o, hora)) / PIEZAS * SEMANA : SEMANA; } return t; };
export const DeObra = {
  // lo que ve todo el mundo: nada de claves
  fotoObra() { const l = this.obras; return { l: l.map((o, i) => ({ id: o.id, nombre: o.nombre, de: o.de, barco: o.barco, h: hechas(o, this.hora), golpe: !!o.golpe, moneda: !!o.moneda, hasta: Math.round(plazo(l, i, this.hora)) })), bota: this.botado, usada: !!this.sigO, nuevo: Math.round(plazo(l, l.length, this.hora)) }; },
  diceObra() { const f = this.fotoObra(); for (const j of this.gente.values()) if (j.envia) this.a(j, { tipo: 'obra', v: 'foto', f, mia: this.miObra(j)?.id || null }); },
  miObra(j) { const k = j.clave || j.id; return this.obras.find(o => o.clave === k) || null; },
  // una pieza hecha por un jugador: si es de las que tocan, va al barco y se cobra como encargo
  piezaObra(p, f) { const o = p === PUERTO_OBRA ? this.obras[0] : null; if (!o || !o.q || faseDe(hechas(o, this.hora)) !== f) return false; o.n++; this.ticObra(true); return true; },
  // no a cada paso: cada pieza nueva de los del astillero, y lo que cambie de dueño la grada
  ticObra(ya = false) { if (!ya && this.hora < (this.tObra || 0)) return; this.tObra = this.hora + 5; const o = this.obras[0]; let c = ya; if (o) { if (!o.q) { o.q = this.hora; c = true; } const h = hechas(o, this.hora); if (h !== o.v) { o.v = h; c = true; } if (h >= PIEZAS) { if (!o.lista) { o.lista = this.hora; c = true; const j = this.fichas.get(o.clave) || this.gente.get(o.clave); if (j) this.aviso(j, `${o.nombre} está acabado. El maestro de El Carenero te espera para botarlo.`); } if (this.obras.length > 1 && this.hora - o.lista > ESPERA_DUENO) { this.bota(o); return; } } } if (c) this.diceObra(); },
  bota(o) { this.obras = this.obras.filter(q => q !== o); this.botado = { id: o.id, nombre: o.nombre, de: o.de, t: this.hora }; const b = { id: o.id, tipo: o.barco, nombre: o.nombre, t: Math.round(Date.now() / 1000) }, j = this.fichas.get(o.clave) || this.gente.get(o.clave); if (j) { j.barcos = [...(j.barcos || []), b]; this.guardaJ(j); this.a(j, { tipo: 'obra', v: 'tuyo', barcos: this.barcosDe(j) }); } else { const g = this.guardados.get(o.clave); if (g) g.barcos = [...(g.barcos || []), b]; } this.estrenaBarco(b, o.clave); this.registrar(`botado ${o.id}`); this.ticObra(true); },
  m_obra(j, m) { const no = t => this.a(j, { tipo: 'obra', v: 'no', t }), a = this.enAstillero(j); if (!a || a.puerto !== PUERTO_OBRA) return no('Acércate al maestro de El Carenero.'); if (j.ob || j.fa || j.ap || this.hora < (j.caido || 0)) return no('Ahora no puedes.'); const o = this.miObra(j);
    if (m.v === 'encarga') { const c = PRECIO.cuter, n = limpiaBarco(m.nombre); if (o) return no('Ya tienes un barco en obra.'); if (!n) return no('Ese nombre no vale. Entre 3 y 24 letras.'); const k = n.toLowerCase(); if (this.obras.some(q => q.nombre.toLowerCase() === k) || [...this.naves.values()].some(q => q.nombre.toLowerCase() === k) || [...this.guardados.values()].some(g => g.barcos?.some(b => b.nombre.toLowerCase() === k))) return no('Ya hay un barco que se llama así.'); if (j.reales < c) return no('No te llega el dinero.');
      if (j.carrera.p.es < PRESTIGIO && m.igual !== true) return this.a(j, { tipo: 'obra', v: 'duda' });
      j.reales -= c; this.sigO = (this.sigO || 0) + 1; this.obras.push({ id: 'o' + this.sigO, clave: j.clave || j.id, de: j.nombre, nombre: n, barco: 'cuter', t: this.hora, q: 0, n: 0 }); this.guardaJ(j); this.registrar(`encargo o${this.sigO}`); this.a(j, { tipo: 'obra', v: 'recibo', c, reales: j.reales, nombre: n, id: 'o' + this.sigO }); return this.ticObra(true); }
    if (!o) return no('No tienes ningún barco en obra.'); if (o !== this.obras[0] || !o.q) return no('Tu barco aún espera sitio en la grada.');
    if (m.v === 'golpe') { if (o.golpe) return; o.golpe = true; return this.diceObra(); }
    if (hechas(o, this.hora) < PIEZAS) return no('Todavía le falta obra.'); if (m.v === 'moneda') { if (o.moneda) return; o.moneda = true; return this.diceObra(); }
    if (m.v === 'bota') { if (!o.moneda) return no('Antes, la moneda bajo el palo.'); this.bota(o); } },
  guardaObras() { return { l: this.obras.filter(o => !/^j\d+$/.test(o.clave)), sig: this.sigO || 0 }; },
  cargaObras(g) { if (!g || !Array.isArray(g.l)) return; this.obras = g.l.filter(o => o && typeof o.id === 'string' && typeof o.clave === 'string' && typeof o.nombre === 'string' && Number.isFinite(o.n) && Number.isFinite(o.q)); this.sigO = g.sig || this.obras.length; } };
