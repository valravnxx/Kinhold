// Kinhold 2 — de dónde sopla (lógica pura; igual para todos con la misma hora). El viento se queda quieto varios minutos y luego rola de
// una vez. Pedido por valravnx (31 dic 2026): maniobrar de vez en cuando, no todo el rato. dir: hacia dónde sopla (rad, de +z hacia +x)
export const CADA = 300, TARDA_ROLAR = 40, MEDIO = -.15, SALTO = .35;   // s entre cambios, s que dura el cambio, rumbo medio y tamaño del salto
const azar = k => { let t = Math.imul(k + 7919 | 0, 0x6D2B79F5); t = Math.imul(t ^ t >>> 15, t | 1); t ^= t + Math.imul(t ^ t >>> 7, t | 61); return ((t ^ t >>> 14) >>> 0) / 4294967296; };
// tres vientos posibles; el siguiente es siempre distinto del de ahora. Cada tres horas se vuelve a empezar la cuenta
const CICLO = 36, memo = new Map(), cual = k => { const c = Math.floor(k / CICLO); let l = memo.get(c); if (!l) { l = [1]; for (let i = 1; i < CICLO; i++) l.push((l[i - 1] + 1 + (azar(c * CICLO + i) < .5 ? 0 : 1)) % 3); if (memo.size > 8) memo.clear(); memo.set(c, l); } return l[k - c * CICLO]; };
const rumbo = k => MEDIO + SALTO * (cual(k) - 1), cuando = k => k * CADA + azar(k * 31 + 5) * 80;   // el tramo k empieza en cuando(k)
const sua = x => { x = Math.max(0, Math.min(1, x)); return x * x * (3 - 2 * x); };
const tramo = t => { let k = Math.floor(t / CADA); if (t < cuando(k)) k--; return k; };
// solo para la página de prueba: lo que se le suma al viento
export const PRUEBA = { d: 0, a: 0 };
export function vientoDir(t) { const k = tramo(t), a = rumbo(k - 1), b = rumbo(k); return PRUEBA.d + a + (b - a) * sua((t - cuando(k)) / TARDA_ROLAR) + .02 * Math.sin(t / 47); }
// el cambio que viene: dentro de cuántos segundos y hacia dónde soplará
export function rolada(t) { const k = tramo(t) + 1; return { en: cuando(k) - t, a: rumbo(k) + PRUEBA.a, de: rumbo(k - 1) + PRUEBA.a }; }
