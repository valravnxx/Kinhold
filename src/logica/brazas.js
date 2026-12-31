// Kinhold 2 — bracear: girar las vergas entre varios (lógica pura). Unos tiran a compás de la braza de una banda y otro deja correr la de la otra.
// La orden la da quien gobierna. Cada tirón a compás gira las vergas un poco; a destiempo no cunde. Si la banda contraria no afloja, se
// agarrotan; si se suelta de más, dan un bandazo. Lo que no cubre un jugador lo cubre la tripulación. En el cúter y la balandra (F.cuchilla) no hay
// vergas: la botavara va entre dos cabos, la escota, que la mete, y la retenida, que la saca. Se tira de uno mientras se afloja el otro.
const lim = (x, a, b) => Math.max(a, Math.min(b, x));
export const COMPAS = 2.2, MARGEN = .34, FINO = .16;            // s entre tirones; lo que se perdona; lo que se celebra
export const TIRAN = 3, AFLOJA = 3, PUESTOS_B = 4;              // puestos 0, 1 y 2, a tirar; el 3, a aflojar
export const TOPE_ALTO = .92, TOPE_BAJO = .06, SUBE_T = .30, CORRE_T = .42; // la tensión de la banda que afloja: cuánto sube con cada tirón y cuánto baja por segundo dejándola correr
const FALTA_ = .13, DESCANSA = 100;                              // desde cuánta diferencia se manda bracear y lo que se espera hasta la siguiente
export const puestoB = i => 'braza' + i, tiran = F => F.TIRAN || TIRAN;
// lo que se dice en cada aparejo: con vergas y con botavara
const DICE = { cuadra: { cierra: '¡A las brazas! El viento viene más de proa: hay que cerrar las vergas.', abre: '¡A las brazas! El viento viene más de popa: hay que abrir las vergas.', deja: 'Dejad las brazas, que la vela se viene abajo.', firme: 'Vergas en su sitio. Mirad cómo corre ahora.', traba: '¡Afloja la otra banda, que se agarrota!', bandazo: '¡Que no se suelte! Aguanta esa braza.', asi: 'Las vergas están bien así.', pide: 'Las velas no van bien. Manda bracear.', popa: 'El viento va a rolar: vendrá más de popa. Estad atentos a las brazas.', proa: 'El viento va a rolar: vendrá más de proa. Estad atentos a las brazas.' },
  cuchilla: { cierra: '¡A la escota! El viento viene más de proa: hay que meter la botavara.', abre: '¡A la retenida! El viento viene más de popa: hay que sacar la botavara.', deja: 'Dejad los cabos, que la vela se viene abajo.', firme: 'La mayor, en su sitio. Mirad cómo corre ahora.', traba: '¡Afloja el otro cabo, que se agarrota!', bandazo: '¡Que no se suelte! Aguanta ese cabo.', asi: 'La mayor está bien así.', pide: 'La mayor no va bien. Manda ajustarla.', popa: 'El viento va a rolar: vendrá más de popa. Estad atentos a la retenida.', proa: 'El viento va a rolar: vendrá más de proa. Estad atentos a la escota.' } };
export const voz = (F, k) => DICE[F.cuchilla ? 'cuchilla' : 'cuadra'][k];
// cazar: se tira de la braza de sotavento; largar: de la de barlovento. lado: 1 babor, -1 estribor. sot: de qué banda viene el viento
export const ladoDe = (dir, barlo) => dir < 0 ? -barlo : barlo;
export class Brazas {
  constructor(de, a, barlo, hora, F = {}) { this.de = de; this.a = a; this.dir = Math.sign(a - de) || 1; this.lado = F.cuchilla ? barlo : ladoDe(this.dir, barlo); this.brega = F.brega || 2.6; this.paso = 'llama'; this.t = hora; this.t0 = 0; this.k = 0; this.ten = .45; this.i = -1; this.fu = [0, 0, 0]; this.total = 5.5 + Math.abs(a - de) * 9; this.bien = 0; this.mal = 0; this.traba = 0; this.atasco = 0; this.ayuda = false; }
  // el tirón más cercano a esa hora y cuánto se aparta de él
  cerca(h) { const i = Math.round((h - this.t0) / COMPAS); return [i, h - this.t0 - i * COMPAS]; }
  get escota() { return this.de + (this.a - this.de) * lim(this.k, 0, 1); }
  // un tirón de un jugador: 2 clavado, 1 a tiempo, 0 a destiempo. En cada compás solo cuenta el primero: aporrear es tirar siempre a destiempo
  jala(q, d, h) { if (this.paso !== 'tira' || !Number.isFinite(d)) return -1; const i = this.cerca(h)[0]; if (i < 0 || q.ci === i) return -1; q.ci = i; const e = Math.abs(d), v = e < FINO ? 2 : e < MARGEN ? 1 : 0; if (v) { this.fu[q.pu] = Math.max(this.fu[q.pu], v === 2 ? 1.35 : 1); this.bien++; q.n++; q.k += 1; } else { this.mal++; this.fu[q.pu] = -.4; q.k += .35; } return v; }
}
export function manda(n, a, barlo) { n.bz = new Brazas(n.ap.escota, a, barlo, n.m.hora, n.F); n.dice(voz(n.F, n.bz.dir < 0 ? 'cierra' : 'abre')); n.m.cambio(n); return n.bz; }
// qué toca: devuelve a cuánto habría que llevar la vela, o null si no hace falta
export function falta(n, buena) { if (n.bz || n.ap.mayor < .5 || Math.abs(n.b.w) > .03 || n.m.hora - (n.ultBz ?? -99) < DESCANSA) return null; return Math.abs(buena - n.ap.escota) > FALTA_ ? buena : null; }
const gente = n => [0, 1, 2, 3].map(i => n.fa.get(puestoB(i)));
// se deja la maniobra sin acabar (se arría, se llega a puerto)
export function corta(n) { if (!n.bz) return; if (n.fase === 'mar' && !n.sola) n.dice(voz(n.F, 'deja'), 'deja', 10); n.bz = null; n.ultBz = n.m.hora; for (const q of gente(n)) if (q) n.acaba(q); n.m.cambio(n); }
export function pasoBrazas(n, dt) {
  const z = n.bz; if (!z) return; const T = tiran(n.F), h = n.m.hora, g = gente(n), pasa = p => { z.paso = p; z.t = h; n.m.cambio(n); }; if (n.ap.mayor < .3 || n.fase !== 'mar') return corta(n);
  if (z.paso === 'llama') { if ((g[AFLOJA] && g.slice(0, TIRAN).filter(Boolean).length >= T - 1 && (g.filter(Boolean).length > T || h - z.t > 22)) || (h - z.t > 45 && g.slice(0, TIRAN).some(Boolean))) { z.t0 = h + 3; pasa('tira'); n.dice('¡Todos a una! Al mismo tiempo.', 'canta', 20); } return; }
  if (z.paso === 'firme') { if (h - z.t > 2.4) { n.bz = null; n.ultBz = h; for (const q of g) if (q) { if (q.pu === AFLOJA ? (q.suelta || 0) > 1 : q.n >= 2) n.hecha('braza', q.quien); n.acaba(q); } n.dice(z.mal > z.bien * .6 ? 'Ya está. Otra vez, más juntos.' : voz(n.F, 'firme')); n.m.cambio(n); } return; }
  // la banda que afloja: con jugador, manda él; si no, la lleva la tripulación
  const af = g[AFLOJA]; if (af?.quien[0] === 'j' && !z.ayuda) { if (af.da) { z.ten -= CORRE_T * dt; af.k += dt * .9; af.suelta = (af.suelta || 0) + dt; } } else { z.ten += (.45 - z.ten) * Math.min(1, dt * 2); if (af) af.k += dt * .25; }
  const i = Math.floor((h - z.t0 - MARGEN - .12) / COMPAS); if (i > z.i && h > z.t0) { z.i = i; let s = 0, hay = 0; for (let p = 0; p < TIRAN; p++) { const q = g[p]; if (q) { hay++; s += q.quien[0] === 'j' ? z.fu[p] : .9; } } z.fu = [0, 0, 0]; if (hay) { if (z.ayuda) s = Math.max(s, z.brega * .7); s *= (1.25 - .5 * z.k) / z.brega; if (!af) s *= .6; const floja = z.ten < TOPE_BAJO; const suya = af?.quien[0] === 'j' && !z.ayuda; if (suya && s > 0) z.ten += SUBE_T; z.traba = 0;
      if (z.ten > TOPE_ALTO) { z.ten = Math.min(1, z.ten); z.traba = 1; n.dice(voz(n.F, 'traba'), 'traba', 6); } else if (floja) { z.ten = .25; z.traba = 2; z.k = Math.max(0, z.k - .10); n.dice(voz(n.F, 'bandazo'), 'bandazo', 6); } else z.k = Math.max(0, z.k + s / z.total);
      // si no sale ni a la de cuatro, la tripulación echa una mano: nadie deja el barco parado
      z.atasco = z.traba || s <= .12 ? z.atasco + 1 : 0; if (z.atasco >= 4 && !z.ayuda) { z.ayuda = true; z.traba = 0; n.dice('Esperad, que os echamos una mano.', 'ayuda', 5); } } }
  z.ten = lim(z.ten, 0, 1); n.ap.escota = z.escota; if (z.k >= 1) { n.ap.escota = z.a; n.dice('¡Bien! Amarrad.', 'firme', 5); pasa('firme'); }
}
// lo que viaja por la red
export const lentoB = z => z && { de: z.de, a: z.a, dir: z.dir, lado: z.lado, paso: z.paso, t0: Math.round(z.t0 * 1000) / 1000 };
