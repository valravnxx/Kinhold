// Kinhold 2 — el vestidor: peinado, prendas y colores. Lo que se cambia se ve al momento en tu marinero y, dentro del juego, lo ven los demás.
import { PEINADOS, COLOR_PELO, LAZOS, PRENDAS, CABE } from '../logica/aspecto.js';
const HUECOS = { pelo: 'Pelo', camisa: 'Camisa', pantalon: 'Pantalón', calzado: 'Calzado', manos: 'Guantes' }, PLANO = { pelo: [1.70, 1.25], camisa: [1.22, 2.5], pantalon: [.62, 2.6], calzado: [.18, 1.5], manos: [1.0, 2.2], todo: [.95, 4.1] };
export function crearVestidor({ $, aspecto, cambia, manda, alAbrir, puede }) {
  const el = $('#vestidor'), raiz = document.documentElement; let hueco = 'pelo', alto = 0, lejos = 0, tm = 0, plano = 'todo';
  const boton = (t, on, f, x) => { const b = document.createElement('button'); b.type = 'button'; b.textContent = t; b.setAttribute('aria-pressed', !!on); if (x) b.className = x; b.onclick = f; return b; }, muestra = (fondo, on, f, n) => { const b = boton('', on, f, 'color'); b.style.background = fondo; b.setAttribute('aria-label', n); return b; };
  const pon = (i, v) => { const a = aspecto().slice(); a[i] = v; if (i === 5 && !v) a[5] = 1; cambia(a); clearTimeout(tm); tm = setTimeout(() => manda(aspecto()), 450); plano = hueco; pinta(); };
  const centra = c => { const b = c.querySelector('[aria-pressed=true]'); if (b && c.scrollWidth > c.clientWidth) c.scrollLeft = b.offsetLeft - c.clientWidth / 2 + b.offsetWidth / 2; };
  function pinta() { const a = aspecto(), P = PRENDAS[hueco], L = $('#vprendas'), C = $('#vcolores'); $('#vhuecos').replaceChildren(...Object.entries(HUECOS).map(([k, n]) => boton(n, k === hueco, () => { hueco = plano = k; pinta(); })));
    if (hueco === 'pelo') { L.replaceChildren(...PEINADOS.map(([, n], i) => boton(n, a[0] === i, () => pon(0, i)))); const lazo = a[0] === 6 || a[0] === 7, r = document.createElement('span'); r.textContent = 'Lazo'; C.replaceChildren(...(a[0] ? COLOR_PELO.map(([c, n], i) => muestra(c, a[1] === i, () => pon(1, i), n)) : []), ...(lazo ? [r, ...LAZOS.map((c, i) => muestra(c, a[2] === i, () => pon(2, i), 'Lazo'))] : [])); }
    else { L.replaceChildren(...P.op.map(([, n], i) => hueco === 'pantalon' && !i ? null : boton(n, a[P.i] === i, () => pon(P.i, i))).filter(Boolean)); C.replaceChildren(...(a[P.i] ? P.tintes.map((t, i) => muestra(`linear-gradient(135deg,${t[0]} 58%,${t[1]} 58%)`, a[P.i + 1] === i, () => pon(P.i + 1, i), 'Color')) : [])); }
    centra(L); centra(C); }
  $('#vazar').onclick = () => { const a = CABE.map(n => Math.random() * n | 0); if (!a[0]) a[0] = 2; if (!a[3]) a[3] = 1; if (!a[5]) a[5] = 1; cambia(a); clearTimeout(tm); tm = setTimeout(() => manda(aspecto()), 450); plano = 'todo'; pinta(); };
  $('#vtodo').onclick = () => { plano = plano === 'todo' ? hueco : 'todo'; }; const V = { abierto: false, giro: 0, mira: 0, dedo: null, nuevo: false, mueve: null,
    abre() { if (V.abierto) return V.cierra(); if (!puede()) return; alAbrir(); V.abierto = V.nuevo = true; plano = 'todo'; el.hidden = false; raiz.classList.add('viste'); pinta(); }, cierra() { if (!V.abierto) return; V.abierto = false; el.hidden = true; raiz.classList.remove('viste'); clearTimeout(tm); manda(aspecto()); alto = lejos = 0; },
    // desde dónde se mira: lo que se está cambiando, dejando sitio al panel
    plano() { const v = innerWidth < innerHeight, baja = innerHeight < 480, [h, d] = PLANO[plano], q = d * (v ? 1.34 : 1); alto = alto ? alto + (h - alto) * .12 : h; lejos = lejos ? lejos + (q - lejos) * .12 : q; return { alto, lejos, sube: .06 * lejos, fov: v ? 38 : 34, dx: v ? 0 : .17, dy: v ? .19 : baja ? 0 : 0 }; } };
  $('#vlisto').onclick = () => V.cierra(); addEventListener('keydown', e => { if (V.abierto && e.key === 'Escape') V.cierra(); }); return V;
}
