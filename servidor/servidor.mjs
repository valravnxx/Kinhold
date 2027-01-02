// Servidor de Kinhold 2: le da red y disco al mundo (src/logica/mundo.js), que es quien manda.
// Se aprovecha del servidor de Kinhold 1: límites por conexión, latido, fichas para volver tras un corte, guardado atómico,
// registro de la charla y cierre ordenado. Lo que guarda va en la carpeta k2/, al lado de lo de antes, que no se toca.
//
// Entrada: si servidor/invitaciones.json tiene códigos (su huella sha256, nunca el código), hace falta uno para entrar.
// Además hay un código corto (cuatro números) que solo está en la carpeta del servidor: en un repositorio público, la huella de cuatro
// números se adivina al momento. Se cambia con herramientas/codigo_corto.mjs, que lo manda cifrado con la clave pública del servidor.
// Las cuentas, con usuario, contraseña y correo, están en servidor/cuentas.mjs. Todos entran con cuenta; solo las
// pruebas (cuentas: { sueltas: true }) dejan entrar con el código o con la ficha de este aparato.
// Uso: node servidor/servidor.mjs [puerto] [archivo]     (del archivo solo se usa su carpeta)
import { WebSocketServer } from 'ws'; import { createHash, randomBytes, generateKeyPairSync, createPublicKey, privateDecrypt } from 'crypto'; import { mkdirSync, readFileSync, writeFileSync, renameSync, appendFileSync, statSync } from 'fs'; import { gunzipSync } from 'zlib';
import { dirname, resolve, join } from 'path'; import { fileURLToPath } from 'url'; import { Limitador, LIMITES } from '../src/logica/limites.js'; import { Mundo, PROTOCOLO, TIC, CABEN, limpiaNombre } from '../src/logica/mundo.js'; import { limpiaAspecto } from '../src/logica/aspecto.js'; import { arreglaNombre } from '../src/logica/personaje.js'; import { lectorCosta } from '../src/logica/costa.js';
import { claveDeOrigen as red } from '../src/logica/cuentas.js'; import { crearSolicitudes } from './solicitudes.mjs'; import { crearCuentas } from './cuentas.mjs';
const AQUI = dirname(fileURLToPath(import.meta.url)), huella = f => createHash('sha256').update(f).digest('hex'), ORIGEN = 1.798e9;
const leeInvitaciones = () => { try { return JSON.parse(readFileSync(join(AQUI, 'invitaciones.json'), 'utf8')).huellas || []; } catch { return []; } };
// la huella de la clave del panel de solicitudes (docs/panel/); sin ella, el panel no abre
const leePanel = () => { try { return JSON.parse(readFileSync(join(AQUI, 'panel.json'), 'utf8')).huella || ''; } catch { return ''; } };
export function crearServidor({ puerto = 8080, carpeta = 'mundo/k2', registrar = () => {}, limites = LIMITES, gracia, latido = 10000, caben = CABEN, porDireccion = 8, invitaciones = leeInvitaciones(), panel = leePanel(), pasado = 0, pruebas = false, cuentas = {} } = {}) {
  mkdirSync(carpeta, { recursive: true }); const archivo = join(carpeta, 'demo.json'), aCharla = join(carpeta, 'charla.jsonl'); let extra = pasado;
  const costaEn = lectorCosta(gunzipSync(readFileSync(join(AQUI, '../src/logica/costa.bin.gz')))), ahora = () => Date.now() / 1000 - ORIGEN + extra;
  const charla = c => { try { let t = 0; try { t = statSync(aCharla).size; } catch {} if (t > 2e7) renameSync(aCharla, aCharla + '.antes'); appendFileSync(aCharla, JSON.stringify({ h: new Date().toISOString(), ...c, p: M.gente.get(c.id)?.clave || undefined }) + '\n'); } catch (e) { registrar(`no se pudo apuntar la charla: ${e.message}`); } };
  const M = new Mundo({ costaEn, clima: true, hora: ahora(), registrar, charla, caben, gracia }); try { M.carga(JSON.parse(readFileSync(archivo, 'utf8'))); } catch (e) { if (e.code !== 'ENOENT') registrar(`el mundo guardado no se pudo leer: ${e.message}`); }
  const aCorto = join(carpeta, 'invitacion.json'); let corto = null; try { corto = JSON.parse(readFileSync(aCorto, 'utf8')); } catch (e) { if (e.code !== 'ENOENT') registrar(`el código corto no se pudo leer: ${e.message}`); }
  const guardaCorto = () => { writeFileSync(aCorto + '.tmp', JSON.stringify(corto), { mode: 0o600 }); renameSync(aCorto + '.tmp', aCorto); };
  if (!corto?.privada) { corto = { privada: generateKeyPairSync('rsa', { modulusLength: 2048, publicKeyEncoding: { type: 'spki', format: 'pem' }, privateKeyEncoding: { type: 'pkcs8', format: 'pem' } }).privateKey, huella: null }; guardaCorto(); }
  const publica = createPublicKey(corto.privada).export({ type: 'spki', format: 'der' }).toString('base64'), largo = c => invitaciones.includes(huella(c.trim().toUpperCase())), vale = c => typeof c === 'string' && (largo(c) || !!corto.huella && huella(c.trim()) === corto.huella);
  // quien falla diez veces espera una hora (en IPv6 cuenta la red entera, no cada dirección)
  const tope = ip => { const f = fallidos.get(red(ip)); if (f && Date.now() - f.t > 3600000) fallidos.delete(red(ip)); return (fallidos.get(red(ip))?.n || 0) >= 10; }, falla = ip => { const f = fallidos.get(red(ip)) || { n: 0 }; f.n++; f.t = Date.now(); fallidos.set(red(ip), f); };
  // las solicitudes de la beta: cualquiera manda la suya; verlas, marcarlas y borrarlas, solo con la clave del panel
  const SO = crearSolicitudes({ carpeta, registrar });
  // lo que dijo un personaje; las líneas de antes de las cuentas solo llevan el nombre
  const olvidaCharla = (p, nombre) => { for (const a of [aCharla, aCharla + '.antes']) try { const t = readFileSync(a, 'utf8'), n = t.split('\n').filter(l => { try { const q = JSON.parse(l); return q.p ? q.p !== p : q.nombre !== nombre; } catch { return true; } }).join('\n'); if (n !== t) { writeFileSync(a + '.tmp', n, { mode: 0o600 }); renameSync(a + '.tmp', a); } } catch (e) { if (e.code !== 'ENOENT') registrar(`no se pudo limpiar la charla: ${e.message}`); } };
  const expulsa = (p, borra, nombre, cod = 4006) => { const j = M.fichas.get(p); if (j) { const w = j.ws; if (w) { j.ws = null; w.jugador = null; w.close(cod, cod === 4001 ? 'otra conexion' : 'cuenta'); } if (borra) M.va(j); else if (w) M.corta(j); } if (borra) { M.guardados.delete(p); M.trampas.delete(p); olvidaCharla(p, limpiaNombre(nombre)); guarda(); } };
  const CU = crearCuentas({ carpeta, M, SO, registrar, guardaMundo: () => guarda(), sinCodigo: !invitaciones.length, expulsa, conCodigo: (c, ip) => { if (tope(ip)) return false; if (vale(c)) return true; falla(ip); return false; }, ...cuentas });
  async function atiendePanel(ws, m, ip) {
    // se abre con la clave o con una cuenta de admin (la de KINHOLD_ADMIN_CORREO, en la máquina)
    if (!CU.esAdmin(CU.deSesion(m.sesion))) { if (tope(ip)) return manda(ws, { tipo: 'panel', ok: false, motivo: 'espera' }); if (typeof m.sesion === 'string') return manda(ws, { tipo: 'panel', ok: false, motivo: CU.conAdmin ? 'noadmin' : 'sinadmin' }); if (!panel) return manda(ws, { tipo: 'panel', ok: false, motivo: 'cerrado' });
      if (typeof m.clave !== 'string' || huella(m.clave) !== panel) { falla(ip); return manda(ws, { tipo: 'panel', ok: false, motivo: 'clave' }); } }
    const s = SO.de(m.id), u = s?.usuario || (typeof m.usuario === 'string' ? m.usuario : null); let x = {}, ok = m.hace === 'lista';
    if (m.hace === 'marca') { if (u) { x = await CU.marca(u, m.estado); ok = x.ok; if (ok && s) SO.marca(s.id, m.estado); } else ok = SO.marca(m.id, m.estado); }
    else if (m.hace === 'borra') { ok = u ? CU.borra(u) : true; if (ok) { if (u) SO.borraDe(u); else ok = SO.borra(m.id); } }
    else if (m.hace === 'obliga') { CU.obliga(m.si); ok = true; } else if (m.hace === 'prueba') { x = await CU.prueba(m.para); ok = x.ok; }
    const cu = CU.lista(), por = new Map(cu.map(c => [c.usuario, c])); manda(ws, { tipo: 'panel', ok, correo: x.correo, apuntado: x.apuntado, estado: x.estado, obligatorias: CU.obligatorias, conClave: CU.conClave, lista: SO.lista().map(q => q.usuario && por.has(q.usuario) ? { ...q, estado: por.get(q.usuario).estado, verificado: por.get(q.usuario).verificado } : q), cuentas: cu }); }
  // cambiar el código corto: hace falta el largo, y todo viaja cifrado para este servidor
  function cambiaCorto(ws, m, ip) { let x = null; if (!tope(ip)) try { x = JSON.parse(privateDecrypt({ key: corto.privada, oaepHash: 'sha256' }, Buffer.from(String(m.c), 'base64')).toString()); } catch {}
    const ok = !!x && typeof x.codigo === 'string' && largo(x.codigo) && /^\d{4,8}$/.test(x.nuevo) && x.hasta > Date.now(); if (ok) { corto.huella = huella(x.nuevo); guardaCorto(); registrar('código corto cambiado'); } else falla(ip); manda(ws, { tipo: 'codigo', ok }); }
  const guarda = () => { try { writeFileSync(archivo + '.tmp', JSON.stringify(M.guarda())); renameSync(archivo + '.tmp', archivo); } catch (e) { registrar(`no se pudo guardar: ${e.message}`); } };
  const wss = new WebSocketServer({ port: puerto, maxPayload: 4096 }); wss.on('error', e => registrar(`error del servidor: ${e.message}`)); const desde = new Map(), fallidos = new Map(), nuevos = new Map(); let ult = null, ultS = '';
  const manda = (ws, m) => { if (ws.readyState !== 1 || ws.bufferedAmount > 262144) return; if (m !== ult) { ult = m; ultS = JSON.stringify(m); } ws.send(ultS); };
  function hola(ws, m, ip) {
    if (m.protocolo !== PROTOCOLO) { manda(ws, { tipo: 'error', motivo: 'version', protocolo: PROTOCOLO }); return ws.close(4000, 'version'); }
    if (m.sesion !== undefined) { const c = CU.deSesion(m.sesion), t = CU.traba(c); if (t) { manda(ws, { tipo: 'error', motivo: t }); return ws.close(4006, t); } const q = CU.conPersonaje(c, m.personaje, m.vuelve === true); if (q.no) { manda(ws, { tipo: 'error', motivo: q.no }); return ws.close({ otra: 4001, lleno: 4002 }[q.no] || 4006, q.no); } return entra(ws, m, q.p, '', CU.esAdmin(c)); }
    let ficha = typeof m.ficha === 'string' && /^[\w-]{20,64}$/.test(m.ficha) ? m.ficha : null; const conocida = ficha && (M.fichas.has(huella(ficha)) || M.guardados.has(huella(ficha)));
    if (CU.obligatorias || conocida && CU.deCuenta(huella(ficha))) { manda(ws, { tipo: 'error', motivo: 'sesion' }); return ws.close(4006, 'sesion'); }
    if (invitaciones.length && !conocida) { if (tope(ip)) { manda(ws, { tipo: 'error', motivo: 'invitacion' }); return ws.close(4005, 'invitacion'); } if (!vale(m.codigo)) { if (m.codigo) falla(ip); manda(ws, { tipo: 'error', motivo: 'invitacion' }); return ws.close(4005, 'invitacion'); } }
    // sin cuenta hay un solo personaje, el de este aparato, y la primera vez se hace
    const pf = conocida ? huella(ficha) : null; if (!pf || !M.resumen(pf).hecho) { const no = m.crea === true && limpiaAspecto(m.aspecto) ? CU.nombreMal(m.nombre, pf) : ''; if (no !== null) { manda(ws, { tipo: 'error', motivo: 'personaje', dice: no }); return ws.close(4006, 'personaje'); } }
    // personajes nuevos desde una misma dirección: pocos por minuto, o una sola persona llenaría las plazas
    if (!conocida) { const k = red(ip), q = (nuevos.get(k) || []).filter(t => Date.now() - t < 60000); if (q.length >= porDireccion) { manda(ws, { tipo: 'error', motivo: 'lleno' }); return ws.close(4004, 'demasiadas'); } q.push(Date.now()); nuevos.set(k, q); if (nuevos.size > 5000) for (const [w, l] of nuevos) if (Date.now() - l.at(-1) > 60000) nuevos.delete(w); }
    // la ficha la propone el navegador al crear: así, si se repite la petición o se corta la red, es el mismo personaje. Y si no se cabe, no se crea nada
    if (!conocida && !ficha) ficha = randomBytes(24).toString('base64url'); const p = huella(ficha); if (!M.fichas.has(p) && M.gente.size >= M.caben) { manda(ws, { tipo: 'error', motivo: 'lleno' }); return ws.close(4002, 'lleno'); } manda(ws, { tipo: 'ficha', ficha }); if (!pf || !M.resumen(pf).hecho) { M.hazPersonaje(p, arreglaNombre(m.nombre), m.aspecto); guarda(); } entra(ws, m, p, ''); }
  function entra(ws, m, clave, nombre, prueba = pruebas) { const v = M.fichas.get(clave); if (v?.ws) { const w = v.ws; v.ws = null; w.jugador = null; w.close(4001, 'otra conexion'); }
    const j = M.entra({ nombre, prueba, clave, envia: x => manda(ws, x) }); if (!j) { manda(ws, { tipo: 'error', motivo: 'lleno' }); return ws.close(4002, 'lleno'); } j.ws = ws; ws.jugador = j; }
  wss.on('connection', (ws, pet) => {
    const ip = String(pet.headers['x-forwarded-for'] || pet.socket.remoteAddress).split(',').pop().trim(), rd = red(ip), n = (desde.get(rd) || 0) + 1; if (n > porDireccion) return ws.close(4004, 'demasiadas'); desde.set(rd, n); ws.on('close', () => { const q = desde.get(rd) - 1; q > 0 ? desde.set(rd, q) : desde.delete(rd); });
    const lm = new Limitador(Date.now(), limites); ws.vivo = true; ws.on('pong', () => { ws.vivo = true; }); ws.on('error', () => {}); const corta = () => setTimeout(() => { if (!ws.jugador) ws.close(4003, 'sin hola'); }, ws.ocupado ? 45000 : 8000); let espera = corta(); const largo_ = () => { clearTimeout(espera); ws.ocupado = true; espera = corta(); }, libre = () => { ws.ocupado = false; clearTimeout(espera); espera = corta(); };
    ws.on('message', (dato, bin) => { try { const p = lm.admitir(Date.now(), dato.length); if (p === 'echar') return ws.close(1008, 'demasiado'); if (p !== 'si') return; let m; try { m = bin ? null : JSON.parse(dato); } catch { m = null; } if (!m || typeof m !== 'object' || Array.isArray(m)) return manda(ws, { tipo: 'error', motivo: 'formato' }); ws.vivo = true; if (m.tipo === 'eco') return manda(ws, { tipo: 'eco', c: Number.isFinite(m.t) ? m.t : 0, t: ahora() }); if (!ws.jugador) { if (m.tipo === 'hola') hola(ws, m, ip); else if (m.tipo === 'clave') manda(ws, { tipo: 'clave', publica }); else if (m.tipo === 'codigo') cambiaCorto(ws, m, ip); else if (m.tipo === 'solicitud') manda(ws, { tipo: 'solicitud', ...SO.pide(m, red(ip)) }); else if (m.tipo === 'panel' || m.tipo === 'cuenta') { if (ws.ocupado) return; largo_(); (m.tipo === 'panel' ? atiendePanel(ws, m, ip) : CU.atiende(m, { ip }).then(r => manda(ws, { tipo: 'cuenta', que: m.que, ...r }))).catch(e => registrar(`mensaje que falla: ${e.stack}`)).finally(() => { if (ws.readyState === 1) libre(); }); } return; } M.mensaje(ws.jugador, m); } catch (e) { registrar(`mensaje que falla: ${e.stack}`); } });
    ws.on('close', () => { clearTimeout(espera); const j = ws.jugador; if (j && j.ws === ws) { j.ws = null; M.corta(j); } }); });
  // a paso fijo; si el proceso se retrasa, se pone al día sin saltos
  let hecho = ahora(); const pasa = () => { const t = ahora(); if (t - hecho > 2) hecho = t - TIC; while (hecho + TIC <= t) { hecho += TIC; try { M.tic(hecho); } catch (e) { registrar(`paso que falla: ${e.stack}`); } } }, tic = setInterval(pasa, TIC * 500);
  const lat = setInterval(() => { for (const ws of wss.clients) { if (!ws.vivo) { ws.terminate(); continue; } ws.vivo = false; ws.ping(); } }, latido), gu = setInterval(guarda, 15000);
  return { wss, mundo: M, ahora, adelanta: s => { extra += s; for (let i = 0; i < s / TIC; i++) { hecho += TIC; M.tic(hecho); } }, listo: new Promise(r => wss.on('listening', () => r(wss.address().port))), cerrar: () => { clearInterval(tic); clearInterval(lat); clearInterval(gu); guarda(); for (const c of wss.clients) c.terminate(); return new Promise(r => wss.close(r)); } };
}
if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  const s = crearServidor({ puerto: Number(process.argv[2]) || 8080, carpeta: join(dirname(resolve(process.argv[3] || 'mundo/mundo.jsonl')), 'k2'), registrar: t => console.log(new Date().toISOString(), t) });
  s.listo.then(p => console.log(`Kinhold 2, protocolo ${PROTOCOLO}, en el puerto ${p}`)); for (const q of ['SIGTERM', 'SIGINT']) process.on(q, () => s.cerrar().then(() => process.exit(0)));
}
