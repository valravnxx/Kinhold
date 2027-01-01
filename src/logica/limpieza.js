// Kinhold 2 — la limpieza como trabajo (lógica pura): cuándo se ensucia un barco, el contrato de limpiar uno amarrado y el peón que friega en marcha.
// Cómo se friega está en fregar.js. Aquí, quién cobra cuánto. valravnx, 31 dic 2026: contratos en puerto y en marcha, y a bordo siempre opcional; el peón cobra por
// todo lo que limpia y, de extra, por lo demás en que eche una mano. LAS CIFRAS SON PROPUESTA DE CLAUDE.
import { ZONAS, Fregado, PAGA_CAPA } from './fregar.js'; import { PUERTOS } from './puertos.js'; import { ConClase } from './barcos.js';
// reales por zona entera (son dos capas) según cómo se vaya; REMATE: lo que se reparten quienes cogieron el contrato si queda todo limpio
export const POR_ZONA = { suelto: PAGA_CAPA * 2, contrato: 8, peon: 10 }, REMATE = 12, LIMPIAN = 2, SUCIO = 3, APURO = 150;
export const seFriega = tipo => !!ZONAS[tipo], cuantasZonas = tipo => Object.values(ZONAS[tipo]).reduce((s, l) => s + l.length, 0);
// zonas que faltan por acabar
export const sucias = fr => fr ? Object.values(fr.s).reduce((s, S) => s + S.z_.filter(z => z.capa < 3).length, 0) : 0;
// qué se ensucia en un viaje. En los barcos grandes no todo: lo que dos personas pueden dejar limpio antes de que salga. s: con qué dado
export const MANCHA = 8, seMancha = (tipo, s) => { const l = Object.values(ZONAS[tipo]).flat().map(z => z[0]); if (l.length <= MANCHA) return null; const d = (x, k) => { const v = Math.sin(k * 127.1 + s * 74.7) * 43758.5453; return v - Math.floor(v); }; return l.map((x, k) => [d(x, k), x]).sort((a, b) => a[0] - b[0]).slice(0, MANCHA).map(q => q[1]); };
// por donde pasa la carga al embarcarla
const PASO = /^(bodega|centro|portalon|escotilla|combes_c)/;
export const DeLimpieza = {
  // al llegar viene sucio entero; al zarpar, la carga vuelve a ensuciar por donde ha pasado. solo: qué zonas
  ensucia(n, s, solo = null) { if (!seFriega(n.F.tipo)) return; const va = solo || seMancha(n.F.tipo, s); if (va && !solo) { n.fr ||= new Fregado(n.F, s); Object.values(n.fr.s).forEach((S, i) => S.limpia(s + i * 7)); solo = va; } if (!n.fr) n.fr = new Fregado(n.F, s); else Object.values(n.fr.s).forEach((S, i) => S.ensucia(s + i * 7, solo)); for (const j of this.aBordo(n)) this.a(j, { tipo: 'mugre', nave: n.id, f: n.fr.foto() }); },
  // quien sube a un barco se entera de cómo está
  ponAlDia() { for (const j of this.gente.values()) { if (j.marco === j.mg) continue; j.mg = j.marco; const n = this.naves.get(j.marco); if (n?.fr && j.envia) this.a(j, { tipo: 'mugre', nave: n.id, f: n.fr.foto() }); } },
  // por cuánto se multiplica lo que paga una capa
  tarifa(j, n) { return (j.limpia === n.id ? POR_ZONA.contrato : j.nave === n.id && j.peon ? POR_ZONA.peon : POR_ZONA.suelto) / POR_ZONA.suelto; },
  limpian(n) { return [...this.gente.values()].filter(j => j.limpia === n.id); },
  // se ofrece si está amarrado, sucio de verdad y con tiempo por delante; con gente ya apuntada, hasta que se acabe
  hayQueLimpiar(n) { const quedan = sucias(n.fr); return n.flota && n.fase === 'amarrado' && n.amarras.proa && n.amarras.popa && quedan > 0 && (this.limpian(n).length || (quedan >= SUCIO && n.sale - this.hora > APURO)) ? quedan : 0; },
  contratos(p) { const l = []; for (const n of this.flota) { const z = n.puerto === p ? this.hayQueLimpiar(n) : 0; if (z) l.push({ id: 'l:' + n.id, tipo: 'limpia', de: p, a: p, nave: n.F.tipo, barco: n.nombre, en: n.id, zonas: z, sale: Math.round(n.sale), gente: this.limpian(n).map(j => j.nombre) }); } return l; },
  m_limpia(j, m) { const p = this.puertoDe(j), n = typeof m.id === 'string' && this.naves.get(m.id.slice(2)); if (p < 0 || !this.cerca(j, PUERTOS[p].tablon, 2.6)) return; if (!n || n.puerto !== p || !this.hayQueLimpiar(n)) return this.aviso(j, 'Ese barco ya está limpio o se va enseguida.'); if (j.nave) return this.aviso(j, 'Ya tienes un trabajo entre manos.'); if (j.limpia) return this.aviso(j, 'Ya tienes un barco que limpiar.'); if (this.limpian(n).length >= LIMPIAN) return this.aviso(j, 'Ya hay bastante gente limpiando ese barco.');
    j.limpia = n.id; j.lz = 0; this.a(j, { tipo: 'limpia', id: n.id }); this.a(j, { tipo: 'dice', q: n.patron, t: `Bien. ${ConClase(n.F.tipo, n.nombre)} está en el muelle: sube, saca el trapo y empieza por donde quieras.` }); this.miraTablon(); },
  dejaLimpieza(j, t) { if (!j.limpia) return; j.limpia = null; this.a(j, { tipo: 'limpia', id: null }); if (t) this.aviso(j, t); this.miraTablon(); },
  // se acabó una zona: si era la última, quienes cogieron el contrato y han frotado algo se reparten el remate
  miraLimpio(n) { if (sucias(n.fr)) return this.miraTablon?.(); const l = this.limpian(n), g = l.filter(j => j.lz > 0), c = g.length ? Math.round(REMATE / g.length) : 0; for (const j of l) { const si = j.lz > 0; if (si) j.reales += c; j.limpia = null; this.a(j, { tipo: 'limpia', id: null, ...(si ? { c, van: j.lz + c, reales: j.reales, barco: n.nombre } : {}) }); if (si) this.a(j, { tipo: 'dice', q: n.patron, t: 'Como nuevo. Ahora sí que da gusto pisar esta cubierta.' }); this.guardaJ(j); } this.miraTablon(); },
  // el barco suelta amarras: el contrato se queda en lo limpiado, que ya está cobrado
  zarpaSucio(n) { for (const j of this.limpian(n)) this.dejaLimpieza(j, `${n.nombre} se va. La limpieza queda en lo que has hecho, que ya está cobrado.`); this.ensucia(n, Math.floor(this.hora) % 997, Object.values(ZONAS[n.F.tipo] || {}).flat().map(z => z[0]).filter(x => PASO.test(x))); } };
