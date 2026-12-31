// El código corto de entrada (cuatro números). Va siempre cifrado: aquí se prepara y el servidor es el único que lo abre.
//   LARGO=… NUEVO=1234 node herramientas/codigo_corto.mjs prepara <clave pública>  > pedido.txt   (vale 30 minutos)
//   node herramientas/codigo_corto.mjs [wss://…]   enseña la clave pública y, si pedido.txt lleva «cifrado:…», lo manda.
// Se sube pedido.txt en una rama servidor-pedido/<algo>: lo hace .github/workflows/servidor.yml y borra la rama.
import { WebSocket } from 'ws'; import { publicEncrypt, createPublicKey } from 'crypto'; import { readFileSync } from 'fs'; import { fileURLToPath } from 'url'; import { resolve } from 'path';
export const cifra = (publica, x) => publicEncrypt({ key: createPublicKey({ key: Buffer.from(publica, 'base64'), type: 'spki', format: 'der' }), oaepHash: 'sha256' }, Buffer.from(JSON.stringify(x))).toString('base64');
if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  if (process.argv[2] === 'prepara') console.log('cifrado:' + cifra(process.argv[3], { codigo: process.env.LARGO, nuevo: process.env.NUEVO, hasta: Date.now() + 18e5 }));
  else { let c = ''; try { c = /^cifrado:(\S+)/m.exec(readFileSync('pedido.txt', 'utf8'))?.[1] || ''; } catch {}
    const ws = new WebSocket(process.argv[2] || 'wss://juego.playkinhold.com'), fin = (k, t) => { console.log(t); process.exit(k); }; setTimeout(() => fin(1, 'no contesta'), 20000); ws.on('error', e => fin(1, e.message)); ws.on('open', () => ws.send(JSON.stringify(c ? { tipo: 'codigo', c } : { tipo: 'clave' })));
    ws.on('message', d => { const m = JSON.parse(d); if (m.tipo === 'clave') fin(0, 'clave pública: ' + m.publica); if (m.tipo === 'codigo') fin(m.ok ? 0 : 1, m.ok ? 'código corto cambiado' : 'el servidor no lo acepta'); }); }
}
