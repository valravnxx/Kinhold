// Kinhold 2 — dónde hay un tonel para echar un pulso (lógica pura): uno en la taberna de cada puerto y uno en la cubierta de cada barco.
// Lo usan los suelos (para que estorbe igual en el servidor y en el navegador), las reglas y el dibujo. Un barco nuevo, una línea aquí.
// g: hacia dónde se pone el primero, visto desde el tonel (0, hacia +z; π/2, hacia +x). El segundo, enfrente. casa: dónde espera el de la taberna
export const TONEL = { r: .29, alto: 1.13, sep: .56 };
export const EN_TABERNA = {
  A: { casa: 'taberna', a: -.35, b: -1.55, g: Math.PI / 2, aparte: [.30, -.95] }, D: { casa: 'g_taberna', a: .45, b: -2.60, g: Math.PI / 2, aparte: [0, 1.05] }, G: { casa: 'h_pulperia', a: -1.0, b: -3.10, g: Math.PI / 2, aparte: [0, -1.05] },
  C: { casa: 'c_meson', a: -1.60, b: -2.10, g: Math.PI / 2, aparte: [-.9, .9] }, K: { casa: 'k_pulperia', a: .90, b: -3.60, g: Math.PI / 2, aparte: [0, -1.05] },
  S: { casa: 's_taberna', a: -2.9, b: -1.9, g: 0, aparte: [-.2, -1.9] },
  T: { casa: 't_taberna', a: .5, b: -2.3, g: Math.PI / 2, aparte: [0, 1.05] } };
export const EN_BARCO = { cuter_liso: { x: 1.55, z: -1.0, g: 0 }, cuter: { x: 1.55, z: -1.0, g: 0 }, balandra: { x: -1.7, z: -7.2, g: Math.PI / 2 }, urca: { x: -1.9, z: 6.2, g: Math.PI / 2 }, bergantin: { x: -1.75, z: -9.2, g: Math.PI / 2 }, fragata: { x: 1.9, z: -12.6, g: Math.PI / 2 } };
// para los suelos: el círculo de los barcos, o una caja donde no los hay, y la caja de cada pueblo [x, z, medio ancho, medio fondo, giro, abajo, arriba]
export const enBarco = t => { const q = EN_BARCO[t]; return [q.x, q.z, TONEL.r]; }, enCaja = t => { const q = EN_BARCO[t], r = TONEL.r * .88; return [q.x - r, q.z - r, q.x + r, q.z + r]; };
export const enPueblo = casas => Object.values(EN_TABERNA).flatMap(q => { const c = casas.find(c => c.c === q.casa); if (!c) return []; const co = Math.cos(c.ry), si = Math.sin(c.ry); return [[c.x + q.a * co + q.b * si, c.z - q.a * si + q.b * co, TONEL.r * .8, TONEL.r * .8, c.ry, c.y, c.y + TONEL.alto]]; });
