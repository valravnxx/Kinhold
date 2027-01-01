// El maestro del astillero de Puerto Aldaba y el de El Carenero: atienden en su sitio, dando un par de pasos. node arte/pueblo/maestros.mjs, después de vecinos.mjs.
// Van los últimos de la lista, para que nadie más cambie de cara. Su sitio, en src/logica/astillero.js.
import { readFileSync, writeFileSync } from 'fs'; import { ASTILLEROS } from '../../src/logica/astillero.js'; const r2 = x => Math.round(x * 100) / 100;
const CARA = { A: 7, C: 21 };   // con qué cara
for (const { id, maestro: m } of ASTILLEROS) { const f = `rec/vecinos${id === 'A' ? '' : '_' + id}.json`, L = JSON.parse(readFileSync(f)).filter(v => !v.maestro), s = Math.sin(m.giro + Math.PI / 2) * .45, c = Math.cos(m.giro + Math.PI / 2) * .45, a = [m.x - s, m.z - c], b = [m.x + s, m.z + c], l = .9 / .6;
  L.push({ c: null, maestro: 1, q: CARA[id], T: [[0, ...a, m.giro], [24, ...a], [24 + l, ...b], [24 + l, ...b, m.giro], [43 + l, ...b], [43 + 2 * l, ...a]].map(t => t.map(r2)), dura: r2(43 + 2 * l) }); writeFileSync(f, JSON.stringify(L)); console.log(id, L.length); }
