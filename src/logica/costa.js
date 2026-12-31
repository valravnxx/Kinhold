// Kinhold 2 — metros hasta la costa (negativo en tierra), de una rejilla de 50 m por casilla que cubre el mapa entero. La misma en el servidor y en el navegador.
// El origen de coordenadas es el de siempre: Puerto Aldaba y Cala Garza no se han movido.
export const MUNDO = { x0: -15200, z0: -34200, ancho: 72000, alto: 60000, paso: 50 };
export const enMapa = (x, z) => x > MUNDO.x0 && z > MUNDO.z0 && x < MUNDO.x0 + MUNDO.ancho && z < MUNDO.z0 + MUNDO.alto;
const CN = MUNDO.ancho / MUNDO.paso, CM = MUNDO.alto / MUNDO.paso;
export const lectorCosta = cb => (x, z) => { const u = (x - MUNDO.x0) / MUNDO.paso - .5, v = (z - MUNDO.z0) / MUNDO.paso - .5, i = Math.floor(u), j = Math.floor(v); if (!(i >= 0 && j >= 0 && i < CN - 1 && j < CM - 1)) return 450; const a = u - i, b = v - j, q = (p, w) => cb[w * CN + p]; return ((q(i, j) * (1 - a) + q(i + 1, j) * a) * (1 - b) + (q(i, j + 1) * (1 - a) + q(i + 1, j + 1) * a) * b) * 2 - 60; };
