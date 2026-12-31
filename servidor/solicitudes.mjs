// Las solicitudes de acceso a la beta cerrada, las que se mandan desde la portada (docs/index.html).
// Llegan por el mismo WebSocket del juego, antes del «hola»: no hace falta abrir nada nuevo en Caddy.
// Se guardan en k2/solicitudes.json, solo en la máquina; nunca en el repositorio. No se apunta la IP.
// Las lee valravnx en docs/panel/, con una clave que solo tiene él: aquí va su huella sha256 (servidor/panel.json).
import { readFileSync, writeFileSync, renameSync } from 'fs'; import { randomBytes } from 'crypto'; import { join } from 'path';
export const TOPE = 5000, POR_HORA = 5, ESTADOS = ['nueva', 'invitada', 'espera'];
const DONDE = ['ordenador', 'movil', 'ambos'], CON = ['solo', 'acompanado'];
const limpia = (t, n) => typeof t === 'string' ? t.replace(/[\u0000-\u0009\u000b-\u001f\u007f\u200b-\u200f\u202a-\u202e\u2066-\u2069]/g, '').trim().slice(0, n) : '';
// lo que llega de fuera sale de aquí con forma conocida, o no sale
export function valida(m) {
  const nombre = limpia(m.nombre, 40).replace(/\s+/g, ' '), correo = limpia(m.correo, 121).toLowerCase(), nota = limpia(m.nota, 500);
  if (nombre.length < 2) return { falta: 'nombre' };
  if (correo.length > 120 || !/^[^\s@<>(),;:"\\]+@[^\s@<>(),;:"\\]+\.[^\s@<>(),;:"\\.]{2,}$/.test(correo)) return { falta: 'correo' };
  if (!DONDE.includes(m.donde)) return { falta: 'donde' };
  if (!CON.includes(m.con)) return { falta: 'con' };
  if (m.acepta !== true) return { falta: 'acepta' };
  return { s: { nombre, correo, donde: m.donde, con: m.con, idioma: m.idioma === 'en' ? 'en' : 'es', nota } };
}
export function crearSolicitudes({ carpeta, registrar = () => {} }) {
  const archivo = join(carpeta, 'solicitudes.json'), veces = new Map(); let l = [], leido = true;
  try { l = JSON.parse(readFileSync(archivo, 'utf8')); if (!Array.isArray(l)) throw Error('no es una lista'); }
  catch (e) { if (e.code !== 'ENOENT') { leido = false; registrar(`las solicitudes no se pudieron leer: ${e.message}`); } l = []; }
  // si el archivo estaba roto no se pisa: se dice que no y se queda para mirarlo
  const guarda = q => { if (!leido) return false; try { writeFileSync(archivo + '.tmp', JSON.stringify(q), { mode: 0o600 }); renameSync(archivo + '.tmp', archivo); l = q; return true; } catch (e) { registrar(`las solicitudes no se pudieron guardar: ${e.message}`); return false; } };
  return {
    // quién: la dirección, solo en memoria y para contar
    pide(m, quien, t = Date.now()) {
      const v = valida(m); if (v.falta) return { ok: false, motivo: 'falta', campo: v.falta };
      for (const [k, q] of veces) if (t - q.t > 36e5) veces.delete(k);
      const q = veces.get(quien) || { n: 0, t }; if (q.n >= POR_HORA) return { ok: false, motivo: 'espera' }; q.n++; veces.set(quien, q);
      // quien ya la mandó la pone al día; se le contesta igual, para no decir a nadie qué correos hay
      const i = l.findIndex(s => s.correo === v.s.correo), hoy = new Date(t).toISOString();
      if (i < 0 && l.length >= TOPE) { registrar('solicitudes: lista llena'); return { ok: false, motivo: 'llena' }; }
      const s = i < 0 ? { id: randomBytes(6).toString('hex'), cuando: hoy, estado: 'nueva', ...v.s } : { ...l[i], ...v.s, otra: hoy };
      return guarda(i < 0 ? [...l, s] : l.with(i, s)) ? { ok: true } : { ok: false, motivo: 'fallo' };
    },
    lista: () => l,
    marca(id, estado) { const i = l.findIndex(s => s.id === id); return i >= 0 && ESTADOS.includes(estado) && guarda(l.with(i, { ...l[i], estado })); },
    borra(id) { return l.some(s => s.id === id) && guarda(l.filter(s => s.id !== id)); } };
}
