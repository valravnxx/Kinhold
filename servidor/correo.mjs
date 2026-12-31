// El cartero: manda los correos de las cuentas con Resend. Viene de Kinhold 1, con los textos de ahora.
// Con la clave en la máquina (RESEND_API_KEY, en /etc/kinhold/correo.env) los manda desde KINHOLD_CORREO_DE. Sin ella no manda nada:
// apunta el código en el registro del servidor, y así se puede probar. La clave nunca va al repositorio ni al registro.
import { enmascarar } from '../src/logica/correo.js';
export const DE = 'Kinhold <cuentas@playkinhold.com>'; const API = 'https://api.resend.com/emails', PIE = '\n\nKinhold 2.0\nhttps://playkinhold.com';
const TEXTOS = {
  es: {
    verificar: ['Tu código de Kinhold: {c}', 'Hola, {u}:\n\nTu código para confirmar el correo es:\n\n    {c}\n\nCaduca en 15 minutos. Si no has sido tú, no hagas nada: sin el código la cuenta no se confirma.'],
    recuperar: ['Cambiar tu contraseña de Kinhold: {c}', 'Hola, {u}:\n\nAlguien ha pedido cambiar la contraseña de tu cuenta de Kinhold. El código es:\n\n    {c}\n\nCaduca en 15 minutos. Si no has sido tú, no hagas nada: tu contraseña sigue siendo la misma.'],
    aviso_clave: ['Se ha cambiado tu contraseña de Kinhold', 'Hola, {u}:\n\nSe acaba de cambiar la contraseña de tu cuenta y se ha cerrado la sesión en los demás aparatos.\n\nSi no has sido tú, cámbiala desde la pantalla de entrar, en «He olvidado la contraseña».'],
    aprobada: ['Ya puedes entrar en la beta de Kinhold 2.0', 'Hola, {u}:\n\nHay sitio para ti en la beta. Entra con tu usuario y la contraseña que elegiste al pedir acceso:\n\n    https://playkinhold.com/jugar/demo/\n\nSe juega en el navegador, en el ordenador o en el móvil. Es una beta y vas a encontrar fallos: cuéntanoslos en el Discord, que nos ayuda mucho.\n\n    https://discord.gg/frKTaM5NNY\n\nBuen viaje.'],
    prueba: ['Correo de prueba de Kinhold', 'Este correo lo has pedido desde el panel. Si lo estás leyendo, el servidor puede mandar los códigos de las cuentas.'] },
  en: {
    verificar: ['Your Kinhold code: {c}', 'Hello, {u}:\n\nYour code to confirm your email is:\n\n    {c}\n\nIt expires in 15 minutes. If this wasn’t you, do nothing: without the code the account isn’t confirmed.'],
    recuperar: ['Change your Kinhold password: {c}', 'Hello, {u}:\n\nSomeone asked to change the password of your Kinhold account. The code is:\n\n    {c}\n\nIt expires in 15 minutes. If this wasn’t you, do nothing: your password stays the same.'],
    aviso_clave: ['Your Kinhold password has been changed', 'Hello, {u}:\n\nYour account password has just been changed and you’ve been signed out on your other devices.\n\nIf this wasn’t you, change it from the sign-in screen, under “I’ve forgotten my password”.'],
    aprobada: ['You’re in: the Kinhold 2.0 beta', 'Hello, {u}:\n\nThere’s a place for you in the beta. Sign in with your username and the password you chose when you asked for access:\n\n    https://playkinhold.com/jugar/demo/\n\nIt runs in your browser, on a computer or a phone. It’s a beta, so you’ll run into bugs: tell us about them on Discord, it helps a lot.\n\n    https://discord.gg/frKTaM5NNY\n\nFair winds.'],
    prueba: ['Kinhold test email', 'You asked for this email from the panel. If you’re reading it, the server can send account codes.'] } };
const poner = (t, d) => t.replace(/\{(\w)\}/g, (_, k) => d[k] ?? '');
export function crearCartero({ clave = process.env.RESEND_API_KEY, de = process.env.KINHOLD_CORREO_DE || DE, registrar = () => {}, pedir = globalThis.fetch } = {}) {
  clave = typeof clave === 'string' ? clave.trim() : '';
  return { conClave: !!clave,
    // Promise<{ ok, apuntado?, motivo? }>
    async enviar({ para, usuario, codigo, idioma = 'es', tipo }) {
      if (!TEXTOS.es[tipo]) throw Error('correo sin texto: ' + tipo);
      if (!clave) { registrar(tipo === 'verificar' ? `código de verificación para «${usuario}»: ${codigo} (sin clave de Resend, no se manda)` : tipo === 'recuperar' ? `código para recuperar la contraseña de «${usuario}»: ${codigo} (sin clave de Resend, no se manda)` : `correo (${tipo}) a «${usuario}» sin mandar: no hay clave de Resend`); return { ok: true, apuntado: true }; }
      const [asunto, cuerpo] = (TEXTOS[idioma] || TEXTOS.es)[tipo], d = { c: codigo, u: usuario };
      try {
        const r = await pedir(API, { method: 'POST', headers: { Authorization: `Bearer ${clave}`, 'Content-Type': 'application/json' }, body: JSON.stringify({ from: de, to: [para], subject: poner(asunto, d), text: poner(cuerpo, d) + PIE }), signal: AbortSignal.timeout(15000) });
        if (r.ok) { registrar(`correo (${tipo}) mandado a «${usuario}» (${enmascarar(para)})`); return { ok: true }; }
        registrar(`Resend no ha mandado el correo (${tipo}) de «${usuario}»: ${r.status}`); return { ok: false, estado: r.status, motivo: 'No se ha podido mandar el correo; prueba más tarde.' };
      } catch (e) { registrar(`Resend no responde (${tipo}, «${usuario}»): ${e?.name || e}`); return { ok: false, motivo: 'No se ha podido mandar el correo; prueba más tarde.' }; }
    } };
}
