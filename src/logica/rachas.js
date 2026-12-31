// Kinhold 2 — las rachas: manchas de viento que corren sobre el agua. La misma cuenta aquí y en la tarjeta gráfica (RACHA_GLSL).
// Pocas y largas (valravnx, 31 dic 2026). Corren siempre hacia el rumbo medio: si giraran con cada cambio de viento, las manchas lejanas barrerían el mar.
import { MEDIO } from './viento.js';
const c = Math.cos(MEDIO), s = Math.sin(MEDIO);
export function racha(x, z, t) { const u = c * x - s * z, v = s * x + c * z - t * 9.5; const a = Math.sin(u * .0040 + 1.3 * Math.sin(v * .0014)) * Math.sin(v * .0029 + 1.1 * Math.sin(u * .0017 + 1.7)), b = Math.sin(u * .0077 + 2.1) * Math.sin(v * .0059 + .6), q = a * .72 + b * .28, k = Math.min(1, Math.max(0, (q - .34) / .16)); return k * k * (3 - 2 * k); }
export const RACHA_GLSL = `float racha(vec2 p){float c=${c.toFixed(6)},s=${s.toFixed(6)},u=c*p.x-s*p.y,v=s*p.x+c*p.y-uT*9.5;float a=sin(u*.0040+1.3*sin(v*.0014))*sin(v*.0029+1.1*sin(u*.0017+1.7)),b=sin(u*.0077+2.1)*sin(v*.0059+.6);return smoothstep(.34,.50,a*.72+b*.28);}`;
