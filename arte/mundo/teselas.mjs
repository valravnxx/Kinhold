// node teselas.mjs <parte> <partes> <salida>: alturas a 8 m de las teselas de 512 m con tierra u orilla. Coordenadas del juego (Puerto Aldaba y Cala Garza, donde siempre)
import { generarMapa, PLAN_ISLAS } from './src/logica/mapa.js'; import { crearPaisaje, bosqueEn } from './src/logica/paisaje.js'; import { readFileSync, writeFileSync } from 'fs';
const [, , q, de, sal] = process.argv, T = 512, P = 8, L = 67, X0 = -15200, Z0 = -34200, lista = JSON.parse(readFileSync('teselas.json')).filter((_, i) => i % de == q);
const n = crearPaisaje(generarMapa(1710, { islas: JSON.parse(readFileSync('plan.json')) })), v = crearPaisaje(generarMapa(1728, { islas: PLAN_ISLAS }));
const cajas = [[1600, 300, 6000, 6600], [9200, 3800, 13600, 7500]].map(b => b.map(k => k - 13000)), O = Buffer.alloc(lista.length * L * L * 5); let o = 0;
for (const [i, j] of lista) { const x0 = X0 + i * T, z0 = Z0 + j * T, a = x0 - X0, b = z0 - Z0 + 5000, t1 = n.riosEn(a - P, b - P, a + T + P, b + T + P, 2600), toca = cajas.some(c => x0 + T + P > c[0] && x0 - P < c[2] && z0 + T + P > c[1] && z0 - P < c[3]), t2 = toca && v.riosEn(x0 + 13000 - P, z0 + 13000 - P, x0 + 13000 + T + P, z0 + 13000 + T + P, 2600);
  for (let r = -1; r <= 65; r++) for (let c = -1; c <= 65; c++) { const x = x0 + c * P, z = z0 + r * P, mx = x - X0, my = z - Z0 + 5000; let h = n.altura(mx, my, t1), d = 0, viejo = false; if (toca && cajas.some(k => x > k[0] && x < k[2] && z > k[1] && z < k[3])) { const w = v.altura(x + 13000, z + 13000, t2); if (w > h) { h = w; viejo = true; } }
    if (h > .2) d = 255 * (viejo ? bosqueEn(v.sitio(x + 13000, z + 13000, h), .2, x + 13000, z + 13000).d : bosqueEn(n.sitio(mx, my, h), .2, mx, my).d); O.writeFloatLE(h, o); O[o + 4] = d; o += 5; } }
writeFileSync(sal, O);
