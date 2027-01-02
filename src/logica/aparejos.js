// Kinhold 2 — equipar tu barco (lógica pura): qué lleva puesto y cuánta bodega le quita. valravnx, 2 ene 2027, 09:15 y 09:23: «equipos de pesca que ocupen almacenaje», y la bodega es el límite: seis sitios en el cúter.
// Lo que se quita se queda en tierra, guardado: no se pierde ni se vuelve a pagar. Se cambia solo en puerto. PRECIOS DE CLAUDE Y PROVISIONALES.
export const HUECOS = 6, EQUIPO = { pesca: { nombre: 'Aparejo de pesca', ocupa: 2, precio: 1200 } };
const lista = l => Array.isArray(l) ? [...new Set(l.filter(k => typeof k === 'string' && Object.hasOwn(EQUIPO, k)))] : [];
// tiene: lo comprado; puesto: lo que va a bordo, que siempre cabe
export const limpiaEquipo = q => { const tiene = lista(q?.tiene); let s = 0; return { tiene, puesto: lista(q?.puesto).filter(k => tiene.includes(k) && (s += EQUIPO[k].ocupa) <= HUECOS) }; };
export const ocupado = puesto => (puesto || []).reduce((s, k) => s + (EQUIPO[k]?.ocupa || 0), 0), huecos = puesto => HUECOS - ocupado(puesto);
// dónde va cada bulto según lo que haya puesto: el equipo se queda con los sitios del suelo de popa, y la carga con los demás
export const SITIO_EQUIPO = { pesca: [1, 3] }, sitiosCarga = puesto => { const no = new Set((puesto || []).flatMap(k => SITIO_EQUIPO[k] || [])); return [0, 1, 2, 3, 4, 5].filter(i => !no.has(i)); };
