// Kinhold 2 — las salidas de pesca (lógica pura). Un cúter o una balandra sale con la red, la cala en el caladero, espera a la deriva, la cobra y vuelve al mismo puerto a vender
// (valravnx, 31 dic 2026 y 1 ene 2027). Dos faenas son de mano: calar la red por la popa y sacar los peces. Lo que no hace nadie lo hace la tripulación.
// El servidor no se fía: la calada se repite aquí con lo que ha hecho la mano, y de los peces se mira que salgan los que había y en un tiempo posible.
import { PUERTOS, bocaDe } from './puertos.js'; import { Calada } from './cala.js'; import { nuevoEncargo } from './trabajos.js';
const lim = (x, a, b) => Math.max(a, Math.min(b, x)), girar = a => Math.atan2(Math.sin(a), Math.cos(a));
// dónde se pesca desde cada puerto y por dónde se va. Con el viento del norte, de través a la ida y a la vuelta. lado: lo que se aparta cada barco
export const CALADEROS = [{ x: -5430, z: -7560, paso: [{ x: -6600, z: -7600 }] }, { x: -5430, z: -7560, paso: [{ x: -3900, z: -7300 }] }, { x: 2260, z: 4900, paso: [] }], MAR = -9;
export const caladeroDe = n => { const c = CALADEROS[n.trabajo.de], k = (n.flota?.i ?? 0) % 4; return { x: c.x + (k % 2 ? 130 : -130), z: c.z + (k > 1 ? 130 : -130) }; };
export const rutaPesca = (n, vuelve) => { const p = n.trabajo.de, c = CALADEROS[p]; return vuelve ? [...[...c.paso].reverse(), { ...bocaDe(p), puerto: p }] : [...c.paso, caladeroDe(n)]; };
export const PANOS = 4, ESPERA = 150, TIC_CALA = 1 / 60, AGUANTA = { cala: 300, cobra: 420 }, DEMASIADO = 480;
// los lances: cada uno con sus peces. En la faena, los tres niveles vienen peor enredados; aquí solo cuántos son
export const PECES = [5, 6, 7], cuantosPeces = (nivel, cal) => Math.max(2, Math.round(PECES[nivel] * (.35 + .65 * cal))), nivelDe = viajes => Math.min(2, Math.floor((viajes || 0) / 3));
export const azarDe = s => { let h = s | 0; return () => (h = Math.imul(h ^ h >>> 15, 1 | h) + 0x6D2B79F5 | 0, ((h ^ h >>> 13) >>> 0) / 4294967296); };
// ---- la calada, repetida: cada suceso es [tic, qué, valor]. f: la mano sobre la red, de -20 a 20, o null al soltar; l: un enganche sacado; m: cuál se tiene cogido, o -1; a: boya, potala y última potala al agua
// viajan en una línea corta, con los tics contados desde el suceso anterior, que un mensaje no puede pasar de 4 KB
export const junta = ev => { let t = 0; return ev.map(([k, q, v]) => { const d = k - t; t = k; return d + q + (v === null ? 'n' : v); }).join(','); };
const abre = s => { if (typeof s !== 'string' || s.length > 4000) return null; let t = 0; const o = []; for (const e of s.split(',')) { const m = /^(\d{1,5})([flma])(-?\d{1,3}|n)$/.exec(e); if (!m) return null; o.push([t += +m[1], m[2], m[3] === 'n' ? null : +m[3]]); } return o; };
export function repite(sem, nivel, ev, max = 60 * 240) { const C = new Calada(PANOS, nivel, azarDe(sem)); C.estira0 = 0; ev = abre(ev); if (!ev) return null; let t = 0, k = 0;
  const pon = ([, q, v]) => { if (q === 'f') C.mano = v === null ? null : { x: lim(v / 20, -1, 1) }; else if (q === 'l') { const l = C.lios[v]; if (l && l.est === 'corre') C.libra(l); } else if (q === 'm') C.lios.forEach((l, i) => { l.mano = i === v; }); else if (q === 'a') avanza(C); };
  for (; t <= max; t++) { while (k < ev.length && ev[k][0] <= t) { const e = ev[k++]; if (!Array.isArray(e) || !Number.isInteger(e[0]) || (e[2] !== null && !Number.isFinite(e[2]) && e[2] !== undefined)) return null; pon(e); } if (C.fase === 'fin') return { cal: lim(C.calidad, 0, 1), t }; if (k >= ev.length && C.fase !== 'corre' && C.fase !== 'estira') return null; C.paso(TIC_CALA); C.avisos.length = 0; }
  return null; }
export function avanza(C) { if (C.fase === 'boya') C.fase = 'potala'; else if (C.fase === 'potala') C.fase = 'corre'; else if (C.fase === 'estira') { C.estira0 = C.estira; C.fase = 'fin'; } }
// dónde hay que estar para cada faena: a popa para calar; en el combés, a babor, para cobrar
export const SITIO_PESCA = { cala: n => n.F.PESCA.cala, cobra: n => n.F.PESCA.cobra };
export const QUE_TRAE = ['Pescado en sal', 'Poca pesca, en sal'];
// ---- a bordo: por dónde va la salida. n.pe.paso: ida, cala, espera, cobra, vuelta
export const empiezaPesca = n => { n.pe = { paso: 'ida', t: 0, cal: 0, quien: null, sem: 0, nivel: 0, t0: 0, npc: 0 }; n.faenado = false; n.ruta.pon(rutaPesca(n, false)); };
export const enFaena = n => !!n.pe && (n.pe.paso === 'cala' || n.pe.paso === 'espera' || n.pe.paso === 'cobra');
const pasa = (n, paso) => { Object.assign(n.pe, { paso, t: 0, quien: null, npc: 0, tot: 0 }); n.m.cambio(n); };
const gente = n => n.m.aBordo(n).filter(j => n.cuadrilla.has(j.id));
// ¿hemos llegado al caladero?
export function pescaAlPaso(n) { if (n.pe?.paso !== 'ida') return false; const c = caladeroDe(n), d = Math.hypot(c.x - n.b.x, c.z - n.b.z); if (d > 70 && !n.ruta.fin && n.ruta.hay) return false; if (d > 400) { n.ruta.pon([c]); return false; }
  for (const [p, q] of [...n.fa]) if (['driza', 'molinete'].includes(p) || p.startsWith('braza')) n.acaba(q); n.bz = null; if (n.timon !== 'mateo') n.llevaMateo(); pasa(n, 'cala'); n.ap.vueltas = n.ap.firme = 0; n.dice('Aquí es. Fuera vela. Uno a la popa, a calar la red.'); return true; }
// con la red en el agua el barco va a la deriva, sin vela; al calar, con la poca arrancada que le queda
export function pescaMar(n, dt) { const { b, ap, pe } = n, h = n.m.hora, g = gente(n); pe.t += dt; pe.tot = (pe.tot || 0) + dt; ap.mayor = Math.max(0, ap.mayor - dt * .14); ap.foques = Math.max(0, ap.foques - dt * .2); const v = pe.paso === 'cala' ? .5 : .16; b.v += (v - b.v) * Math.min(1, dt * .35); b.w = 0; b.cana = 0; b.x += Math.sin(b.rumbo) * b.v * dt; b.z += Math.cos(b.rumbo) * b.v * dt;
  if (n.ma.cola.length === 0 && n.timon === 'mateo' && pe.paso !== 'vuelta') n.ma.cana = true;
  if (pe.paso === 'espera') { if (pe.t > (g.length ? ESPERA : 60)) { pasa(n, 'cobra'); n.dice('Ya ha pescado bastante. Al costado, a cobrar la red y sacar los peces.'); } return; }
  if (pe.quien) { const j = n.m.gente.get(pe.quien); if (!j?.envia || j.marco !== n.id) { pe.quien = null; pe.t = 0; n.m.cambio(n); } else if (h - pe.t0 > AGUANTA[pe.paso]) { n.m.a(j, { tipo: 'pesca', v: 'fuera' }); pe.quien = null; pe.t = 0; n.m.cambio(n); } return; }
  // sin nadie que la haga, la tripulación
  if (!pe.npc) { if (pe.t > (g.length ? 90 : 4) || pe.tot > DEMASIADO) { pe.npc = h + (pe.paso === 'cala' ? 55 : 70); if (g.length) n.dice(pe.paso === 'cala' ? 'Ya la calamos nosotros.' : 'Ya la cobramos nosotros.'); n.m.cambio(n); } else if (g.length && pe.t > 30) n.dice(pe.paso === 'cala' ? 'La red, a popa: hay que calarla.' : 'La red, al costado: hay que sacar los peces.', 'red' + pe.paso, 40); return; }
  if (h >= pe.npc) pe.paso === 'cala' ? calada(n, .7) : cobrada(n, .7); }
export function calada(n, cal) { n.pe.cal = cal; pasa(n, 'espera'); n.dice(cal > .8 ? 'Bien calada. Ahora, a esperar.' : cal > .45 ? 'No ha quedado mal. Ahora, a esperar.' : 'Ha salido hecha un lío. Algo pescará. Ahora, a esperar.'); }
// el mundo empieza con el barco ya fuera: con la red a bordo y de vuelta
export function enElCaladero(n) { const c = caladeroDe(n); Object.assign(n.b, { x: c.x, z: c.z, rumbo: 0, v: 3 }); Object.assign(n.pe, { paso: 'vuelta', cal: .7 }); n.encargo = nuevoEncargo(MAR, n.trabajo.de, QUE_TRAE[0], 'bcb', 'bodega'); n.faenado = true; n.ruta.pon(rutaPesca(n, true)); }
// parte: qué parte de los peces ha salido entera. Lo que se trae ocupa de dos a cinco bultos
export function cobrada(n, parte) { const r = n.pe.cal * parte, k = 2 + Math.round(3 * lim(r, 0, 1)), m = n.m; m.sueltaBrazos(n); n.sueltos = []; n.encargo = nuevoEncargo(MAR, n.trabajo.de, QUE_TRAE[r > .35 ? 0 : 1], 'bcbcb'.slice(0, k), 'bodega'); n.trinca = 0; n.faenado = true; pasa(n, 'vuelta'); n.ruta.pon(rutaPesca(n, true)); n.llevaMateo(); n.dice(r > .6 ? '¡Buena pesca! Vela arriba, que volvemos a casa.' : 'Red a bordo. Vela arriba, que volvemos a casa.'); m.cambio(n); }
export const pescaLenta = n => n.pe && { paso: n.pe.paso, quien: n.pe.quien, npc: !!n.pe.npc, cal: Math.round(n.pe.cal * 100) / 100 };
// ---- lo que se le añade al mundo
export const DePesca = {
  m_pesca(j, m) { const n = this.en(j), pe = n?.pe; if (!pe) return; const fuera = t => { this.a(j, { tipo: 'pesca', v: 'fuera' }); if (t) this.aviso(j, t); };
    if (m.v === 'empieza') { if (!['cala', 'cobra'].includes(pe.paso) || pe.quien && pe.quien !== j.id || pe.npc || j.fa || j.ap || j.carga !== null || !n.cuadrilla.has(j.id) || this.hora < (j.caido || 0)) return fuera(pe.quien && pe.quien !== j.id ? 'Con la red ya está otro.' : pe.npc ? 'Ya la lleva la tripulación.' : ''); const s = SITIO_PESCA[pe.paso](n); if (j.nivel !== 'cubierta' || Math.hypot(j.x - s.x, j.z - s.z) > 3) return fuera();
      if (n.timon === j.id) n.timon = null; Object.assign(pe, { quien: j.id, t0: this.hora, sem: 1 + Math.floor(Math.random() * 1e9), nivel: nivelDe(j.viajes) }); this.cambio(n); return this.a(j, { tipo: 'pesca', v: 'empieza', paso: pe.paso, sem: pe.sem, nivel: pe.nivel, panos: PANOS, peces: cuantosPeces(pe.nivel, pe.cal) }); }
    if (pe.quien !== j.id) return fuera(); if (m.v === 'deja') { pe.quien = null; pe.t = 0; this.cambio(n); return; } if (m.v !== 'hecho') return; const t = this.hora - pe.t0;
    if (pe.paso === 'cala') { const r = repite(pe.sem, pe.nivel, m.ev); if (!r || r.t * TIC_CALA > t + 3) { this.registrar(`calada que no cuadra (${j.id})`); return fuera('Esa calada no ha valido. Prueba otra vez.') || (pe.quien = null, pe.t = 0, this.cambio(n)); } n.hecha('calar', j.id); calada(n, r.cal); }
    else if (pe.paso === 'cobra') { const N = cuantosPeces(pe.nivel, pe.cal), l = typeof m.l === 'string' && /^[012]+$/.test(m.l) && m.l.length === N ? m.l : null; if (!l || t < N * 3) { this.registrar(`red que no cuadra (${j.id})`); return fuera('Esa red no ha valido. Prueba otra vez.') || (pe.quien = null, pe.t = 0, this.cambio(n)); } const bien = [...l].filter(c => c === '2').length, roto = [...l].filter(c => c === '1').length; for (let i = 0; i < bien + Math.floor(roto / 2); i++) n.hecha('pez', j.id); cobrada(n, (bien + roto * .5) / N); } } };
export { girar as girar_ }; void PUERTOS;
