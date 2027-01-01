// Kinhold 2 — tus personajes (valravnx, 1 ene 2027): hasta tres, cada uno con su nombre, su aspecto, su prestigio, su dinero y su ropa. Aquí se elige con cuál
// se entra y se hace uno nuevo. El aspecto se decide una vez: lo enseña el vestidor en su modo de crear. Quien guarda y comprueba es el servidor (servidor/cuentas.mjs).
// Interfaz provisional.
import { PERSONAJES } from '../logica/personaje.js'; import { deCasa, conArmario, conFijo, ROPA } from '../logica/aspecto.js'; import { PUERTOS } from '../logica/puertos.js'; import { puestoDe } from '../logica/carrera.js'; import { nombrePuesto } from './perfil.js';
export function crearElenco({ $, vest, prueba }) {
  const caja = $('#elenco'), en = (n, c, t) => { const e = document.createElement(n); if (c) e.className = c; if (t !== undefined) e.textContent = t; return e; }, num = n => String(n).replace(/\B(?=(\d{3})+$)/g, document.documentElement.lang === 'en' ? ',' : '.');
  let l = [], sel = null, hace = null, ocupado = false, abierto = false, modo = 'lista'; const dice = t => { $('#elmal').textContent = t || ''; };
  const V = { fijo: true, get abierto() { return abierto; }, cierra() { abierto = false; caja.hidden = true; } };
  const muestra = () => { caja.hidden = false; if (vest.otro !== V) vest.presta(V); abierto = true; };
  function pinta() {
    const L = $('#ellista'), q = l.find(p => p.id === sel); L.replaceChildren(); for (const p of l) { const b = en('button', 'ficha'), d = en('div'); b.type = 'button'; b.setAttribute('aria-pressed', p.id === sel); const n = en('b', 'tal', p.nombre); d.append(n, en('span', '', p.hecho ? nombrePuesto(puestoDe(p.prestigio), !!p.as[ROPA]) : 'Falta darle nombre y aspecto')); const e = en('div', 'datos'); e.append(en('span', '', `${num(p.reales)} reales`), en('span', '', p.barco ? 'Embarcado' : PUERTOS[p.puerto]?.nombre || '')); b.append(d, e); b.onclick = () => elige(p.id); L.append(b); }
    for (let i = l.length; i < PERSONAJES; i++) { const b = en('button', 'ficha nueva'); b.type = 'button'; b.append(en('span', '', 'Nuevo personaje')); b.onclick = () => crea(); L.append(b); }
    const otro = l.find(p => p.barco && p.id !== sel); $('#elaviso').hidden = modo !== 'lista' || !otro || !q; if (otro) { const a = en('b', 'tal', otro.nombre); $('#elaviso').replaceChildren(a, ' ', en('span', '', 'va embarcado. Si entras con otro, deja el trabajo: no cobra y puede perder prestigio.')); }
    $('#elborra').hidden = modo !== 'lista' || !q; $('#elseguro').hidden = modo !== 'borra'; $('#elentra').hidden = modo !== 'lista'; $('#elentra').disabled = ocupado || !q; $('#elentra').textContent = ocupado ? 'Un momento…' : q && !q.hecho ? 'Terminarlo' : otro ? 'Entrar y dejar el trabajo' : 'Entrar'; }
  const elige = id => { if (ocupado) return; sel = id; modo = 'lista'; dice(''); const p = l.find(q => q.id === id); if (p) prueba(p.as); pinta(); };
  // uno nuevo, o terminar el que viene de antes, que conserva su ropa
  function crea(p = null) { if (ocupado) return; caja.hidden = true; const de = p?.as || deCasa(0); vest.crea({ as: conArmario(p ? de : conFijo(vest.azar(), de)), nombre: '', avisa: p ? 'Tu marinero conserva su dinero, su ropa y su prestigio. Solo falta decir cómo se llama y cómo es.' : '', vuelve: l.length || hace.vuelve ? () => { l.length ? lista(l, hace, p?.id || sel) : hace.vuelve(); } : null, hecho: async (nombre, as) => { const r = await hace.crea({ ...(p?.id ? { id: p.id } : {}), nombre, as }); if (!r) return null; if (!r.ok || r.espera) return r; lista(r.personajes, hace, r.id); return r; } }); }
  // h: { crea(datos), borra(datos), entra(ficha), vuelve } — lo pone entrada.js. Crear y borrar devuelven { ok, motivo, personajes }
  function lista(q, h, id) { l = q; hace = h; ocupado = false; modo = 'lista'; dice(''); sel = (l.find(p => p.id === id) || [...l].sort((a, b) => b.t - a.t)[0])?.id || null; if (!l.length) return crea(); muestra(); elige(sel); }
  $('#elentra').onclick = () => { const p = l.find(q => q.id === sel); if (!p || ocupado) return; if (!p.hecho) return crea(p); ocupado = true; dice(''); pinta(); hace.entra(p); };
  $('#elborra').onclick = () => { modo = 'borra'; $('#elnombre').value = ''; $('#elcomo').textContent = l.find(q => q.id === sel).nombre; dice(''); pinta(); $('#elnombre').focus(); }; $('#elno').onclick = () => elige(sel);
  $('#elsi').onclick = async () => { if (ocupado) return; ocupado = true; const r = await hace.borra({ id: sel, nombre: $('#elnombre').value }); ocupado = false; if (!r) return dice('El servidor no contesta. Prueba otra vez en un momento.'); if (r.ok) { caja.hidden = true; return r.personajes.length ? lista(r.personajes, hace) : lista([], hace); } dice(r.motivo); };
  $('#elayuda').onclick = () => { $('#elinfo').hidden = !$('#elinfo').hidden; }; $('#elcuenta').onclick = () => { if (!ocupado) hace.vuelve?.(); };
  // sin cuenta: uno solo, que se hace y se entra. viejo: el que había en este aparato, si falta terminarlo
  const solo = (viejo, entra, vuelve) => { l = []; sel = null; hace = { vuelve, crea: async d => { entra(d); return { ok: true, espera: true }; } }; crea(viejo ? { as: viejo.as } : null); };
  return { lista, solo, get abierto() { return abierto || vest.creando; }, cierra() { ocupado = false; if (vest.abierto) vest.cierra(); V.cierra(); }, mal(t) { ocupado = false; if (abierto) { pinta(); dice(t); } else vest.mal?.(t); } };
}
