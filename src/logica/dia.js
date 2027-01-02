// Kinhold 2 — la hora del día y el tiempo (lógica pura). Salen de la hora del servidor, así que todos ven lo mismo a la vez (valravnx, 2 ene 2027: «sincronizar la hora del día del juego a todo el mundo… y la meteorología y todo»).
// Provisional, de Claude: cuánto dura el día y cada cuánto cambia el tiempo.
export const DIA = 3600;                  // s de verdad que dura un día del juego
const sua = x => { x = Math.max(0, Math.min(1, x)); return x * x * (3 - 2 * x); };
// minuto en que la luz es ya del todo la de cada rato; entre uno y otro, se mezclan
const LUZ = [[0, 'alba'], [4, 'alba'], [10, 'dia'], [34, 'dia'], [39, 'tarde'], [43, 'tarde'], [48, 'noche'], [56, 'noche'], [60, 'alba']];
// por dónde va el sol (hacia él) y dónde está la luna
const SOL = [[-6, [.90, .06, .44]], [2, [.86, .17, .34]], [20, [.56, .60, -.50]], [41, [.80, .28, -.52]], [48, [.84, .08, -.54]]], LUNA = [.45, .55, -.60];
// qué luz hay: de una a otra (de, a, k de 0 a 1), hacia dónde está el astro, cuánto se apaga en el relevo del sol y la luna, y el nombre del rato
export function luzDe(t) {
  const m = ((t % DIA) + DIA) % DIA / DIA * 60; let i = 0; while (i < LUZ.length - 2 && m >= LUZ[i + 1][0]) i++;
  const [m0, de] = LUZ[i], [m1, a] = LUZ[i + 1], k = de === a ? 0 : sua((m - m0) / (m1 - m0)), no = de === 'noche' ? 1 - k : a === 'noche' ? k : 0;
  const s = m > 52 ? m - 60 : m; let j = 0; while (j < SOL.length - 2 && s >= SOL[j + 1][0]) j++; const u = sua((s - SOL[j][0]) / (SOL[j + 1][0] - SOL[j][0])), w = sua((no - .28) / .44);
  const sol = [0, 1, 2].map(q => (SOL[j][1][q] * (1 - u) + SOL[j + 1][1][q] * u) * (1 - w) + LUNA[q] * w);
  return { de, a, k, sol, baja: 1 - .65 * Math.sin(Math.PI * no), nombre: k < .5 ? de : a, hora: m };
}
// ---- el tiempo: cada diez minutos, más o menos, puede cambiar. De la calma no se pasa de golpe al temporal, y el temporal dura un solo rato
export const RATO = 600;
const azar = k => { let t = Math.imul(k + 4241 | 0, 0x6D2B79F5); t = Math.imul(t ^ t >>> 15, t | 1); t ^= t + Math.imul(t ^ t >>> 7, t | 61); return ((t ^ t >>> 14) >>> 0) / 4294967296; };
const esTemporal = k => azar(k * 3) < .10 && !(azar(k * 3 - 3) < .10), suelto = k => esTemporal(k) ? 'temporal' : azar(k * 3 + 1) < .36 ? 'calma' : 'brisa';
export function tiempoDe(t) { let k = Math.floor(t / RATO); if (t - k * RATO < azar(k * 3 + 2) * 180) k--; const e = suelto(k); return e === 'calma' && (esTemporal(k - 1) || esTemporal(k + 1)) ? 'brisa' : e; }
