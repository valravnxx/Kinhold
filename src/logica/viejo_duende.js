// El viejo duende: juego de dados de taberna, inventado por valravnx y sus amigos. Lógica pura: sin dibujo, sin red y sin azar propio.
// Tres dados por cabeza. Se tiran todos los que te quedan, por turnos. Cada 1 rompe ese dado; quien se queda sin dados, pierde.
// Todos iguales (con dos o tres, y que no sean unos): rompes un dado del rival, nunca el último. Con un solo dado, un 6 te devuelve el segundo; al tercero no se vuelve.
export const DADOS = 3;
export const nueva = (empieza = 0) => ({ dados: [DADOS, DADOS], turno: empieza, tirada: 0, fin: false, gana: null, como: null });
export const seisCaras = azar => 1 + Math.floor(azar() * 6);
// caras: lo que ha salido, una por dado que le queda a quien le toca. Cambia la partida y cuenta lo ocurrido
export function aplica(p, caras) {
  if (p.fin) throw Error('la partida ha terminado');
  const yo = p.turno, el = 1 - yo, n = p.dados[yo];
  if (!Array.isArray(caras) || caras.length !== n || !caras.every(c => Number.isInteger(c) && c >= 1 && c <= 6)) throw Error('tirada imposible');
  const unos = caras.flatMap((c, i) => c === 1 ? [i] : []), iguales = n > 1 && caras.every(c => c === caras[0]) && caras[0] !== 1;
  const r = { quien: yo, caras: caras.slice(), rotos: unos, ojos: unos.length === 2, nefasta: unos.length === 3, iguales, rompeRival: false, seLibra: false, vuelve: false, fin: false };
  p.dados[yo] -= unos.length;
  if (iguales) { if (p.dados[el] > 1) { p.dados[el]--; r.rompeRival = true; } else r.seLibra = true; }
  if (n === 1 && caras[0] === 6) { p.dados[yo] = 2; r.vuelve = true; }
  p.tirada++;
  if (!p.dados[yo]) { p.fin = r.fin = true; p.gana = el; p.como = r.nefasta ? 'nefasta' : r.ojos ? 'ojos' : 'uno'; } else p.turno = el;
  r.dados = p.dados.slice(); return r;
}
export const tira = (p, azar) => aplica(p, Array.from({ length: p.dados[p.turno] }, () => seisCaras(azar)));
