// Kinhold 2 — la limpieza como trabajo (lógica pura): cuándo se ensucia un barco, el contrato de limpiar uno amarrado y el peón que friega en marcha.
// Cómo se friega está en fregar.js. Aquí, quién cobra cuánto. valravnx, 31 dic 2026: contratos en puerto y en marcha, y a bordo siempre opcional; el peón cobra por
// todo lo que limpia y, de extra, por lo demás en que eche una mano. valravnx, 1 ene 2027: el contrato se cobra solo cuando queda limpio el barco entero. Nivelado el 1 ene, 14:03: tardó 10 minutos por 16 reales, y navegar deja de 5 a 6 el minuto; en tierra se busca algo menos, unos 4. El peón, lo mismo por zona: no cobra por embarcar, y así queda como uno más del cúter.
import { ZONAS, Fregado, PAGA_CAPA } from './fregar.js'; import { PUERTOS } from './puertos.js'; import { ConClase } from './barcos.js';
// reales por zona entera (son dos capas) según cómo se vaya. El contrato se cobra al acabar el barco, cada uno lo que ha limpiado. SUCIO: con cuántas zonas se ofrece; APURO: y con cuánto tiempo por cada una, que entre dos dé tiempo
export const POR_ZONA = { suelto: PAGA_CAPA * 2, contrato: 10, peon: 10 }, LIMPIAN = 2, SUCIO = 3, APURO = 80;
export const seFriega = tipo => !!ZONAS[tipo], cuantasZonas = tipo => Object.values(ZONAS[tipo]).reduce((s, l) => s + l.length, 0);
// zonas que faltan por acabar
export const sucias = fr => fr ? Object.values(fr.s).reduce((s, S) => s + S.z_.filter(z => z.capa < 3).length, 0) : 0;
// qué se ensucia en un viaje. No todo: lo que da tiempo a dejar limpio antes de que salga (una zona son unos dos minutos y medio, y un barco de línea está amarrado unos once). s: con qué dado
export const MANCHA = 4, seMancha = (tipo, s) => { const l = Object.values(ZONAS[tipo]).flat().map(z => z[0]); if (l.length <= MANCHA) return null; const d = (x, k) => { const v = Math.sin(k * 127.1 + s * 74.7) * 43758.5453; return v - Math.floor(v); }; return l.map((x, k) => [d(x, k), x]).sort((a, b) => a[0] - b[0]).slice(0, MANCHA).map(q => q[1]); };
// por donde pasa la carga al embarcarla
const PASO = /^(bodega|centro|portalon|escotilla|combes_c)/;
export const DeLimpieza = {
  // al llegar viene sucio entero; al zarpar, la carga vuelve a ensuciar por donde ha pasado. solo: qué zonas
  ensucia(n, s, solo = null) { if (!seFriega(n.F.tipo)) return; const va = solo || seMancha(n.F.tipo, s); if (va && !solo) { n.fr ||= new Fregado(n.F, s); Object.values(n.fr.s).forEach((S, i) => S.limpia(s + i * 7)); solo = va; } if (!n.fr) n.fr = new Fregado(n.F, s); else Object.values(n.fr.s).forEach((S, i) => S.ensucia(s + i * 7, solo)); for (const j of this.aBordo(n)) this.a(j, { tipo: 'mugre', nave: n.id, f: n.fr.foto() }); },
  // quien sube a un barco se entera de cómo está
  ponAlDia() { for (const j of this.gente.values()) { if (j.marco === j.mg) continue; j.mg = j.marco; const n = this.naves.get(j.marco); if (n?.fr && j.envia) this.a(j, { tipo: 'mugre', nave: n.id, f: n.fr.foto() }); } },
  // por cuánto se multiplica lo que paga una capa
  tarifa(j, n) { return (j.nave === n.id && j.peon ? POR_ZONA.peon : POR_ZONA.suelto) / POR_ZONA.suelto; },
  limpian(n) { return [...this.gente.values()].filter(j => j.limpia === n.id); },
  // se ofrece si está amarrado, sucio de verdad y con tiempo por delante; con gente ya apuntada, hasta que se acabe
  hayQueLimpiar(n) { const quedan = sucias(n.fr); return n.flota && n.fase === 'amarrado' && n.amarras.proa && n.amarras.popa && quedan > 0 && (this.limpian(n).length || (quedan >= SUCIO && n.sale - this.hora > APURO * quedan)) ? quedan : 0; },
  contratos(p) { const l = []; for (const n of this.flota) { const z = n.puerto === p ? this.hayQueLimpiar(n) : 0; if (z) l.push({ id: 'l:' + n.id, tipo: 'limpia', de: p, a: p, nave: n.F.tipo, barco: n.nombre, en: n.id, zonas: z, sale: Math.round(n.sale), gente: this.limpian(n).map(j => j.nombre) }); } return l; },
  m_limpia(j, m) { const p = this.puertoDe(j), n = typeof m.id === 'string' && this.naves.get(m.id.slice(2)); if (p < 0 || !this.cerca(j, PUERTOS[p].tablon, 2.6)) return; if (!n || n.puerto !== p || !this.hayQueLimpiar(n)) return this.aviso(j, 'Ese barco ya está limpio o se va enseguida.'); if (j.nave) return this.aviso(j, 'Ya tienes un trabajo entre manos.'); if (j.limpia) return this.aviso(j, 'Ya tienes un barco que limpiar.'); if (this.limpian(n).length >= LIMPIAN) return this.aviso(j, 'Ya hay bastante gente limpiando ese barco.');
    j.limpia = n.id; j.lz = 0; this.a(j, { tipo: 'limpia', id: n.id }); this.a(j, { tipo: 'dice', q: n.patron, t: `Bien. ${ConClase(n.F.tipo, n.nombre)} está en el muelle: sube, saca el trapo y empieza por donde quieras. Cobras cuando quede limpio entero.` }); this.miraTablon(); },
  dejaLimpieza(j, t) { if (!j.limpia) return; j.limpia = null; this.a(j, { tipo: 'limpia', id: null }); if (t) this.aviso(j, t); this.miraTablon(); },
  // se acabó una zona: si era la última, quienes cogieron el contrato cobran lo que ha limpiado cada uno
  miraLimpio(n) { if (sucias(n.fr)) return this.miraTablon?.(); for (const j of this.limpian(n)) { const c = Math.round((j.lz || 0) * POR_ZONA.contrato), si = c > 0; if (si) j.reales += c; j.limpia = null; this.a(j, { tipo: 'limpia', id: null, ...(si ? { c, zonas: Math.max(1, Math.round(j.lz)), reales: j.reales, barco: n.nombre } : {}) }); if (si) this.a(j, { tipo: 'dice', q: n.patron, t: 'Como nuevo. Ahora sí que da gusto pisar esta cubierta.' }); this.guardaJ(j); } this.miraTablon(); },
  // el barco suelta amarras sin estar limpio: el contrato se acaba y no se cobra
  zarpaSucio(n) { for (const j of this.limpian(n)) this.dejaLimpieza(j, `${n.nombre} se va sin quedar limpio entero, y así la limpieza no se cobra.`); this.ensucia(n, Math.floor(this.hora) % 997, Object.values(ZONAS[n.F.tipo] || {}).flat().map(z => z[0]).filter(x => PASO.test(x))); } };
