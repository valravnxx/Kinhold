// Kinhold 2 — faenas del cúter (lógica pura): el ancla, el agua de la sentina y el cabo que se lanza al muelle.
export const fondoEn = costa => Math.min(28, 2.5 + Math.max(0, costa) * .07);         // hondura aproximada a tantos metros de la orilla
export const nuevaAncla = () => ({ estado: 'arriba', cabo: 0, x: 0, z: 0, prof: 0 });
// cuánto agarra: con menos de tres veces la hondura en cabo, el ancla se arrastra
export const garrea = (a, viento) => a.estado !== 'fondo' || a.cabo < a.prof ? 0 : Math.max(0, 3 - a.cabo / a.prof) * .32 * viento.v / 8.5;
export function fondeado(b, a, viento, dt) { const g = garrea(a, viento), sx = Math.sin(viento.dir), sz = Math.cos(viento.dir); a.x += sx * g * dt; a.z += sz * g * dt; const R = Math.sqrt(Math.max(0, a.cabo * a.cabo - a.prof * a.prof)), dx = b.x - a.x, dz = b.z - a.z, tx = a.x + sx * R - b.x, tz = a.z + sz * R - b.z, d = Math.hypot(tx, tz), v = Math.min(1.1, d * .12); if (d > .01) { b.x += tx / d * v * dt; b.z += tz / d * v * dt; } const q = Math.hypot(dx, dz); if (q > R + 1.5) { const k = Math.min(1, dt * .8); b.x += (a.x + dx / q * R - b.x) * k; b.z += (a.z + dz / q * R - b.z) * k; } let r = viento.dir + Math.PI + .22 * Math.sin(a.t = (a.t || 0) + dt * .11) - b.rumbo; r = Math.atan2(Math.sin(r), Math.cos(r)); b.w = Math.max(-.10, Math.min(.10, r * .25)); b.rumbo += b.w * dt; b.v *= Math.exp(-dt * .9); return g; }
export const TOPE_AGUA = .85;                                                       // se inunda, pero el barco no se pierde
export const entraAgua = (nivel, pesos, v, dt) => Math.min(Math.max(nivel, TOPE_AGUA), nivel + dt * (.0002 + .0006 * Math.min(1, v / 5) + pesos[2] * .0045));
export const POR_BOMBAZO = .034;
// el cabo lanzado: fuerza 0..1 y desvío; dónde cae respecto a la mano, en metros
export const lanza = (fuerza, desvio, hacia) => { const d = 1.6 + fuerza * 9, a = hacia + desvio; return { x: Math.sin(a) * d, z: Math.cos(a) * d }; };
