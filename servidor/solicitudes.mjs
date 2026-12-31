// Las solicitudes de acceso a la beta cerrada, las que se mandan desde la portada (docs/index.html). Desde el 31 dic 2026 cada una va con su
// cuenta (servidor/cuentas.mjs): por qué quiere entrar (nota) y de dónde conoce el juego (de). Las de antes no tienen cuenta y siguen aquí.
// Llegan por el mismo WebSocket del juego, antes del «hola»: no hace falta abrir nada nuevo en Caddy.
// Se guardan en k2/solicitudes.json, solo en la máquina; nunca en el repositorio. No se apunta la IP.
// Las lee valravnx en docs/panel/, con una clave que solo tiene él: aquí va su huella sha256 (servidor/panel.json).
import { readFileSync, writeFileSync, renameSync } from 'fs'; import { randomBytes } from 'crypto'; import { join } from 'path';
export const TOPE = 5000, POR_HORA = 5, ESTADOS = ['nueva', 'invitada', 'espera'];
const DONDE = ['ordenador', 'movil', 'ambos'], CON = ['solo', 'acompanado'];
const limpia = (t, n) => typeof t === 'string' ? t.replace(/[\u0000-\u0009\u000b-\u001f\u007f\u200b-\u200f\u202a-\u202e\u2066-\u2069]/g, '').trim().slice(0, n) : '';
// lo que llega de fuera sale de aquí con forma conocida, o no sale
export function valida(m) {
  const nombre = limpia(m.nombre, 40).replace(/\s+/g, ' '), correo = limpia(m.correo, 121).toLowerCase(), nota = limpia(m.nota, 500), de = limpia(m.de, 120).replace(/\s+/g, ' ');
  if (nombre.length < 2) return { falta: 'nombre' };
  if (correo.length > 120 || !/^[^\s@<>(),;:"\\]+@[^\s@<>(),;:"\\]+\.[^\s@<>(),;:"\\.]{2,}$/.test(correo)) return { falta: 'correo' };
  if (!DONDE.includes(m.donde)) return { falta: 'donde' };
  if (!CON.includes(m.con)) return { falta: 'con' };
  if (m.porque && nota.length < 4) return { falta: 'nota' };
  if (m.porque && de.length < 2) return { falta: 'de' };
  if (m.acepta !== true) return { falta: 'acepta' };
  return { s: { nombre, correo, donde: m.donde, con: m.con, idioma: m.idioma === 'en' ? 'en' : 'es', nota, ...(de ? { de } : {}) } };
}
export function crearSolicitudes({ carpeta, registrar = () => {} }) {
  const archivo = join(carpeta, 'solicitudes.json'), veces = new Map(); let l = [], leido = true;
  try { l = JSON.parse(readFileSync(archivo, 'utf8')); if (!Array.isArray(l)) throw Error('no es una lista'); }
  catch (e) { l = []; if (e.code !== 'ENOENT') { registrar(`las solicitudes no se pudieron leer: ${e.message}`); try { renameSync(archivo, `${archivo}.roto-${Date.now()}`); } catch { leido = false; } } }
  // si el archivo estaba roto se aparta, para mirarlo, y se sigue con una lista nueva; si no se puede apartar, no se pisa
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
      if (l[i]?.usuario) return { ok: true };   // ya va con una cuenta: desde fuera no se toca
      const s = i < 0 ? { id: randomBytes(6).toString('hex'), cuando: hoy, estado: 'nueva', ...v.s } : { ...l[i], ...v.s, otra: hoy };
      return guarda(i < 0 ? [...l, s] : l.with(i, s)) ? { ok: true } : { ok: false, motivo: 'fallo' };
    },
    valida: m => valida({ ...m, porque: true }),
    // la de una cuenta nueva. El estado manda en la cuenta, no aquí. Si ese correo tenía otra de antes, sin cuenta, se quita cuando lo confirma
    pon(s, usuario) { return guarda([...l, { id: randomBytes(6).toString('hex'), cuando: new Date().toISOString(), estado: 'nueva', ...s, usuario }]); },
    confirma(usuario, correo) { const q = l.filter(s => s.usuario || s.correo !== correo.toLowerCase()); return q.length === l.length || !l.some(s => s.usuario === usuario) || guarda(q); },
    corrige(usuario, correo) { const i = l.findIndex(s => s.usuario === usuario); return i < 0 || guarda(l.with(i, { ...l[i], correo: correo.toLowerCase() })); },
    borraDe(usuario) { return guarda(l.filter(s => s.usuario !== usuario)); }, de: id => l.find(s => s.id === id) || null,
    lista: () => l,
    marca(id, estado) { const i = l.findIndex(s => s.id === id); return i >= 0 && ESTADOS.includes(estado) && guarda(l.with(i, { ...l[i], estado })); },
    borra(id) { return l.some(s => s.id === id) && guarda(l.filter(s => s.id !== id)); } };
}
