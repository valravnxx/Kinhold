// Kinhold 2 — los personajes de una cuenta (lógica pura). valravnx, 1 ene 2027: hasta tres, para que ser pirata con uno no estropee la reputación de los demás.
// Cada uno tiene su nombre, su aspecto (fijo desde que se crea), su prestigio, su dinero y su ropa. Lo usan el servidor y el navegador.
export const PERSONAJES = 3, NOMBRE_MIN = 2, NOMBRE_MAX = 24;
const MENUDAS = new Set(['de', 'del', 'la', 'las', 'los', 'el', 'y', 'e', 'i', 'da', 'do', 'dos', 'von', 'van', 'der', 'of', 'the']);   // «Juan de la Cruz»
export const arreglaNombre = n => typeof n === 'string' ? n.normalize('NFC').replace(/[\u2019\u0060\u00b4]/g, "'").replace(/\s+/g, ' ').trim().replace(/(^|[ '-])(\p{L}+)/gu, (t, a, p) => a + (a && MENUDAS.has(p) ? p : p[0].toUpperCase() + p.slice(1))) : '';
// para comparar: sin mayúsculas, acentos ni signos. «José Ruiz» y «jose  ruiz» son el mismo
export const claveDeNombre = n => arreglaNombre(n).replace(/ı/g, 'i').normalize('NFD').replace(/\p{M}/gu, '').toLowerCase().replace(/[^\p{L}]/gu, '');
export function motivoNombre(n) { const t = arreglaNombre(n); if (!t) return 'Ponle un nombre.'; if (!/^\p{Script=Latin}+(?:(?: |-|'|\. )\p{Script=Latin}+)*$/u.test(t)) return 'El nombre solo puede llevar letras, espacios, guiones y apóstrofos.'; if (claveDeNombre(t).length < NOMBRE_MIN) return 'Ese nombre es demasiado corto.'; if ([...t].length > NOMBRE_MAX) return `El nombre no puede pasar de ${NOMBRE_MAX} letras.`; return null; }
