// Kinhold 2 — la conexión. Con servidor, por WebSocket; sin él, el mismo mundo (src/logica/mundo.js) corre aquí dentro para jugar solo.
import { Mundo, PROTOCOLO, TIC } from '../logica/mundo.js';
const lee = k => { try { return localStorage.getItem(k); } catch { return null; } }, pon = (k, v) => { try { v === null ? localStorage.removeItem(k) : localStorage.setItem(k, v); } catch {} };
export function conectar({ url, nombre, aspecto, codigo, sesion, personaje, crea = false, costaEn, al, ficha: clave = 'k2-ficha' }) {
  if (!url) {   // solo: el mundo avanza con cada cuadro
    const q = new URLSearchParams(location.search), M = new Mundo({ costaEn, clima: !q.has('foto'), hora: 400, flota: !window.PRUEBA_BARCOS && !window.PRUEBA_DANO && !window.PRUEBA_COMBATE && (!q.has('foto') || q.has('flota')) }), T0 = performance.now() / 1000 - 400; let h = 400, j = null; const cola = [], pasa = () => { while (cola.length) al(JSON.parse(cola.shift())); };
    const R = { solo: true, en: true, retraso: .1, rtt: 0, mundo: M, get yo() { return j; }, hora: () => window.HORA ?? performance.now() / 1000 - T0, manda(m) { M.mensaje(j, JSON.parse(JSON.stringify(m))); pasa(); }, avanza(t) { if (t - h > 3 && !window.MARCHA) h = t - TIC; while (h + TIC <= t) { h += TIC; M.tic(h); } M.afina(t); pasa(); }, cierra() {} };
    setTimeout(() => { j = M.entra({ nombre, aspecto: aspecto(), prueba: true, clave: null, envia: m => cola.push(JSON.stringify(m)) }); pasa(); }, 0); return R; }
  if (crea && !sesion && !lee(clave)) pon(clave, btoa(String.fromCharCode(...crypto.getRandomValues(new Uint8Array(24)))).replaceAll('+', '-').replaceAll('/', '_'));
  let ws = null, yaDentro = false, fin = false, dijo = '', porque = '', fallos = 0, ecos = [], des = Date.now() / 1000 - 1.798e9 - performance.now() / 1000;
  const R = { solo: false, en: false, retraso: .16, rtt: null, hora: () => performance.now() / 1000 + des, manda(m) { if (ws?.readyState === 1) ws.send(JSON.stringify(m)); }, avanza() {}, cierra() { fin = true; ws?.close(); } }, eco = () => R.manda({ tipo: 'eco', t: performance.now() });
  setInterval(() => { if (R.en) eco(); }, 2500);
  function abre() { if (fin) return; let hecho = false; try { ws = new WebSocket(url); } catch { return falla(); } const w = ws, corta = setTimeout(() => setTimeout(() => { if (!hecho) w.close(); }, 1500) /* si el aparato se ha quedado parado, primero lee lo que ya había llegado */, 7000); w.onopen = () => w.send(JSON.stringify({ tipo: 'hola', nombre, aspecto: aspecto(), crea: crea || undefined, codigo, protocolo: PROTOCOLO, ...(sesion ? { sesion, personaje, vuelve: yaDentro || undefined } : { ficha: lee(clave) || undefined }) }));
    w.onmessage = e => { const m = JSON.parse(e.data); if (m.tipo === 'eco') { const n = performance.now(), v = n - m.c; ecos.push({ v, d: m.t + v / 2000 - n / 1000 }); ecos = ecos.slice(-12); const b = ecos.reduce((a, c) => c.v < a.v ? c : a), q = b.d - des; R.rtt = Math.round(v); des += Math.abs(q) > .5 || ecos.length < 4 ? q : q * .2;
        // cuanto más irregular es la red, un poco más de margen para que nada vaya a tirones
        const peor = [...ecos].sort((a, c) => c.v - a.v)[1]?.v ?? v; R.retraso += (Math.min(.45, .13 + (peor - b.v) / 1000 * .9) - R.retraso) * .3; return; }
      if (m.tipo === 'error') { porque = m.motivo; dijo = m.dice; } if (m.tipo === 'ficha') return pon(clave, m.ficha); if (m.tipo === 'bienvenida') { hecho = yaDentro = true; clearTimeout(corta); fallos = 0; R.en = true; des = m.t - performance.now() / 1000; ecos = []; for (let i = 0; i < 4; i++) setTimeout(eco, 60 + i * 150); } al(m); };
    w.onclose = e => { clearTimeout(corta); const iba = R.en; R.en = false; if (fin || w !== ws) return; const mal = { 4000: 'version', 4001: 'otra', 4002: 'lleno', 4004: 'demasiadas', 4005: 'invitacion', 4006: porque || 'cuenta' }[e.code]; if (mal) { fin = true; return al({ tipo: 'nada', motivo: mal, dice: dijo }); } if (iba) al({ tipo: 'corte' }); falla(); }; }
  function falla() { if (++fallos === 3) al({ tipo: 'sinred' }); setTimeout(abre, Math.min(8000, 700 * fallos)); }
  abre(); return R;
}
