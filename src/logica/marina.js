// Kinhold 2 — las salidas de la Marina (lógica pura): desde su patio, en Puerto Aldaba, un cúter armado sale a por un corsario. De una a cuatro personas, con Mateo de
// patrón, un artillero y un carpintero. Aprobado por valravnx el combate y meterlo en el juego (1 ene 2027, 12:47); los viajes militares dentro de una tripulación son
// idea suya (31 dic, 17:24, y 1 ene, 8:59). PROPUESTA DE CLAUDE, a confirmar: que se pida en el patio de la Marina, los nombres de los barcos, la paga y el prestigio.
// Se aparece ya en la mar y se vuelve al patio al acabar: la travesía entera, con su muelle y su hora, queda para cuando haya sitio en el puerto.
import { Nave } from './nave.js'; import { fichaDe } from './barcos.js'; import { deCasa } from './aspecto.js'; import { SITIOS, aPuerto } from './duelo.js'; import { fuera } from './bote.js'; import { deAntes, puestoDe, PUESTOS } from './carrera.js'; import { TINO } from './combate.js';
// lo que se espera a que se apunte más gente; lo que se ve hundirse al otro antes de volver; cuántas puede haber a la vez; cuántos van en cada una
export const ESPERA = 45, CELEBRA = 14, SALIDAS = 3, VAN = 4, ARRIMA = 3;   // ARRIMA: lo que hay que haber hecho: tres pasos de la carga que salgan bien, un tiro, una docena de bombazos, o unos segundos con un agujero o levantando a alguien
// lo que se cobra y el prestigio, según acabe. Quien no arrima el hombro no cobra ni gana prestigio
// LA PAGA, nivelada con los viajes (valravnx, 1 ene, 14:03: navegar deja de 5 a 6 el minuto): en 16 combates con alguien ayudando, 6,7 minutos de media y 10 ganados, más la espera; con 70 salen unos 6 el minuto
export const PREMIO = { gana: { paga: 70, es: 6 }, tablas: { paga: 25, es: 2 }, pierde: { paga: 0, es: 0 } };
// trozos de mar abierta al oeste de Puerto Aldaba, lejos de las rutas de la compañía y de los caladeros (lo comprueba la prueba)
export const AGUAS = [{ x: -10000, z: -4000 }, { x: -13200, z: -9600 }, { x: -13600, z: -5600 }], NOMBRES = [['La Centella', 'Cuervo Negro'], ['El Relámpago', 'La Víbora'], ['La Vigilante', 'El Tiburón']];
const S = SITIOS[1], PATIO = [[2.6, 7.4], [1.7, 6.1], [2.7, 4.9], [1.7, 7.9]].map(([x, z]) => aPuerto(S, x, z)), claveDe = j => j.clave || j.id;
export const enPatio = j => j.marco === 'p0' && j.nivel === 'cubierta' && S.cerca(j.x, j.z);
export const DeMarina = {
  // ---- apuntarse, dejarlo y no esperar más
  m_marina(j, m) { const v = m.v, s = this.juntaDe(j); this.salidas ||= [];
    if (v === 'deja') { if (!s) return; s.van = s.van.filter(i => i !== j.id); return this.diceJunta(); }
    if (v === 'zarpa') { if (!s || s.van[0] !== j.id) return; s.t = this.hora; return; }
    if (v !== 'apunta' || s || !enPatio(j) || this.hora < j.pasa || this.hora < (j.caido || 0) || j.fa || j.ob || this.enDuelo(j)) return;
    if (j.nave || j.cita || j.limpia) return this.aviso(j, 'Ya tienes un trabajo entre manos.'); if (j.carga !== null) return this.aviso(j, 'Suelta primero lo que llevas.'); if (j.herido) return this.aviso(j, 'Con esa herida no embarcas. Que te vea el cirujano.');
    let q = this.salidas.find(k => k.est === 'junta'); if (q && q.van.length >= VAN) return this.aviso(j, 'Esa salida ya está completa. Espera a que zarpe.');
    if (!q) { if (this.salidas.length >= SALIDAS) return this.aviso(j, 'Ahora no queda ningún cúter armado. Vuelve dentro de un rato.'); const k = [0, 1, 2].find(i => !this.salidas.some(s => s.k === i)); this.salidas.push(q = { k, est: 'junta', t: this.hora + ESPERA, van: [] }); }
    q.van.push(j.id); this.diceJunta(); },
  juntaDe(j) { return this.salidas?.find(s => s.est === 'junta' && s.van.includes(j.id)) || null; },
  fotoJunta() { const s = this.salidas?.find(s => s.est === 'junta'); return s ? { t: Math.round(s.t * 100) / 100, van: s.van } : null; },
  diceJunta() { this.salidas = this.salidas.filter(s => s.est !== 'junta' || s.van.length); this.todos({ tipo: 'marina', junta: this.fotoJunta() }); },
  // ---- a la mar: los dos barcos, su gente, y cada uno en su cubierta
  armada(k, yo) { const F = fichaDe('cuter'), n = new Nave('n' + this.sigN++, NOMBRES[k][yo ? 0 : 1], this, F); n.marina = 1; n.puerto = 0; n.trabajo = { id: 'marina' + k, tipo: 'marina', nave: 'cuter', que: '', bultos: '', de: 0, a: 0, base: 0, tareas: {} }; n.fase = 'mar'; n.lejos = true; n.timon = 'mateo'; n.trinca = 3; n.agua = .06; Object.assign(n.ap, { mayor: .45, foques: 1, vueltas: 3, firme: 1, escota: .45, tom: 63 }); n.ruta.pon([]); n.ma.x = F.TIMON.x; n.ma.z = F.TIMON.z; n.alHundir = () => this.retira(n); this.naves.set(n.id, n); return n; },
  sale_(s) { const van = s.van.map(i => this.gente.get(i)).filter(j => j?.envia && j.marco === 'p0' && !j.nave && !j.cita && !j.fa && !this.enDuelo(j)); if (!van.length) { s.van = []; return this.diceJunta(); }
    for (const i of s.van) { const j = this.gente.get(i); if (j && !van.includes(j)) this.aviso(j, 'La Marina ha zarpado sin ti.'); }
    const A = AGUAS[s.k], n = this.armada(s.k, true), e = this.armada(s.k, false), F = n.F; e.corsario = 1; Object.assign(n.b, { ...A, rumbo: this.dir - 1.2, v: 3 }); Object.assign(e.b, { ...fuera(n.b, 136, 102), rumbo: n.b.rumbo + .5, v: 3 }); Object.assign(s, { est: 'mar', n, e, t0: this.hora, fin: null, hizo: new Map() }); this.cambio(n); this.cambio(e);
    van.forEach((j, i) => { j.nave = n.id; n.cuadrilla.add(j.id); const w = F.anda({ x: [.95, -.95, .8, -.8][i], z: [-2.2, -2.2, -.6, -.6][i], nivel: 'cubierta' }, 0, 0); this.traslada(j, { marco: n.id, x: w.x, z: w.z, giro: 0 }, `A bordo de ${n.nombre}. Hay un corsario a la vista.`); j.inmune = this.hora + 15; });
    // la dotación; los corsarios afinan un poco menos
    this.arma(n, { gente: [['Tomás', 'artillero', 1, deCasa(3)], ['Ramón', 'carpintero', 1, deCasa(5)]] }); this.arma(e, { gente: [['Bruno', 'artillero', 1, deCasa(6)], ['Gaspar', 'carpintero', 1, deCasa(8)]], tino: TINO * 1.3 }); this.enfrenta(n, e); this.diceJunta(); },
  // de un sitio a otro con la pantalla a oscuras un momento
  traslada(j, q, t) { if (j.fa) this.deja(j); this.sueltaCarga(j); if (j.abatido) this.todos({ tipo: 'herido', id: j.id, v: j.herido ? 1 : 0 }); Object.assign(j, { ...q, nivel: 'cubierta', alto: null, anim: 'quieto', abatido: 0, caido: 0, credito: 1, toca: true, ayuda: null, lev: null, tapa: null, cn: null, pasa: this.hora + 1.2 }); this.a(j, { tipo: 'traslado', marco: j.marco, x: j.x, z: j.z, nivel: 'cubierta', giro: j.giro, t }); this.guardaJ(j); },
  // un barco de la Marina, o el corsario, se quita del mundo con su dotación
  retira(n) { if (!this.naves.has(n.id)) return; this.desarma(n); n.trabajo = n.encargo = null; this.quitaNave(n); },
  // ---- cada paso
  ticMarina() { if (!this.salidas?.length) return; for (const s of [...this.salidas]) {
    if (s.est === 'junta') { const a = s.van.length; s.van = s.van.filter(i => { const j = this.gente.get(i); return j?.envia && j.marco === 'p0' && Math.hypot(j.x - PATIO[0].x, j.z - PATIO[0].z) < 40; }); if (s.van.length !== a) { this.diceJunta(); if (!s.van.length) continue; } if (this.hora >= s.t) this.sale_(s); continue; }
    if (s.est === 'vuelve') { if (this.hora >= s.t) { this.retira(s.n); this.retira(s.e); this.salidas = this.salidas.filter(q => q !== s); this.diceJunta(); } continue; }
    const { n, e } = s, vive = this.naves.has(n.id), suyos = vive ? [...n.cuadrilla].map(i => this.gente.get(i)).filter(j => j && !j.bot) : [];
    if (vive && n.cm) for (const j of suyos) { const k = claveDe(j), v = n.cm.bien?.[j.id] || 0; if (v) { n.cm.bien[j.id] = 0; s.hizo.set(k, (s.hizo.get(k) || 0) + v); } if (j.fa?.f === 'bomba') { const d = j.fa.k - (j.fa.visto || 0); j.fa.visto = j.fa.k; s.hizo.set(k, (s.hizo.get(k) || 0) + d / 4); } if (j.tapa || j.lev) s.hizo.set(k, (s.hizo.get(k) || 0) + .05); }
    // a pique: la gente queda nadando, como en cualquier otro viaje, y el corsario se va
    if (!vive) { this.retira(e); this.salidas = this.salidas.filter(q => q !== s); this.diceJunta(); continue; }
    if (n.hun) { if (!s.fin) this.acabaMarina(s, suyos, 'pierde'); for (const j of suyos) this.diceMarina(j, s); continue; }
    if (!s.fin && n.cm?.gana) this.acabaMarina(s, suyos, 'gana'); if (!s.fin && n.cm?.con2) this.acabaMarina(s, suyos, 'tablas');
    // todos desconectados o en el agua lejos: no se queda un combate sin nadie
    if (!suyos.some(j => j.envia)) { if (!s.sin) s.sin = this.hora; if (this.hora - s.sin > 20) this.vuelve_(s); continue; } s.sin = 0;
    if (s.fin && this.hora - s.fin.t > (s.fin.como === 'gana' ? CELEBRA : 5)) this.vuelve_(s); } },
  vuelve_(s) { const { n, e } = s; let i = 0; for (const k of [...n.cuadrilla]) { const j = this.gente.get(k); if (!j || j.bot) continue; this.sale(j, n); const q = PATIO[i++ % PATIO.length]; this.diceMarina(j, s); this.traslada(j, { marco: 'p0', x: q.x, z: q.z, giro: S.ry + Math.PI }, 'De vuelta en el patio de la Marina.'); } /* los barcos siguen un momento, mientras la pantalla se oscurece */ s.est = 'vuelve'; s.t = this.hora + 2; },
  // la cuenta de cada uno, en cuanto se sabe cómo acaba: si luego el barco se hunde, lo ganado, ganado está. Se apunta en su carrera, pero no es un viaje de la compañía
  acabaMarina(s, l, como) { s.fin = { como, t: this.hora }; s.pago = new Map(); const P = PREMIO[como], min = Math.max(1, Math.round((this.hora - s.t0) / 60)); for (const j of l) { const si = (s.hizo.get(claveDe(j)) || 0) >= ARRIMA, c = si ? P.paga : 0, es = si ? P.es : 0, C = j.carrera ||= deAntes(j.viajes), antes = puestoDe(C.p.es); j.reales += c; C.p.es += es; C.ganado += c; (C.marina ||= { gana: 0, tablas: 0, pierde: 0 })[como]++; const ya = puestoDe(C.p.es); s.pago.set(j.id, { tipo: 'finmarina', como, min, c, es, hizo: si, sube: ya > antes ? PUESTOS[ya][0] : null }); this.guardaJ(j); } },
  diceMarina(j, s) { const m = s.pago?.get(j.id); if (!m) return; s.pago.delete(j.id); this.a(j, { ...m, reales: j.reales, carrera: j.carrera }); } };
