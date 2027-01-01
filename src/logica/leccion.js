// Kinhold 2 — la instrucción de sable de la Marina (valravnx, 31 dic 2026 y 1 ene 2027: en la Marina te enseñan a luchar, para los asaltos). Lógica pura.
// Seis lecciones, cada una con una sola cosa. El instructor repite siempre lo mismo para que se aprenda a verlo venir; sus golpes no quitan vida. La última es un duelo de verdad.
// PROPUESTA DE CLAUDE, a confirmar: el sitio (la batería de Puerto Aldaba, hasta que exista la capital), las seis lecciones y el nombre del instructor.
import { DT, R, Rival, nadie } from './duelo_reglas.js';
// clave, metas: [[qué se cuenta, cuántas]]. Los textos, en duelo_vista.js
export const LECCIONES = [['guardia', [['para', 4]]], ['contesta', [['contesta', 3]]], ['rompe', [['fuerte', 2], ['estocada', 1]]], ['adelanta', [['adelanta', 3]]], ['amago', [['amago', 2]]], ['examen', [['gana', 1]]]], EXAMEN = LECCIONES.length - 1;
// el instructor: un rival que solo sabe hacer lo de la lección
export class Instructor {
  constructor(n, azar = Math.random) { this.n = n; this.k = LECCIONES[n][0]; this.t = 0; this.fue = 0; this.mem = []; this.r = n === EXAMEN ? new Rival('marinero', azar) : null; }
  piensa(P, i, dt = DT) {
    if (this.r) return this.r.piensa(P, i, dt); const yo = P.p[i], o = P.p[1 - i], m = nadie(), d = Math.hypot(o.x - yo.x, o.z - yo.z); if (P.fase !== 'pelea') { this.t = 0; return m; } const libre = yo.est === 'libre' || yo.est === 'para', k = this.k; this.t += dt;
    const quiere = k === 'rompe' || k === 'amago' ? 1.75 : 1.6; if (libre || yo.est === 'prepara') m.frente = d > quiere + .10 ? 1 : d < quiere - .32 ? -.7 : 0;
    if (k === 'guardia' || k === 'contesta') { const cada = k === 'guardia' ? 1.5 : 2.0; if (!libre) this.t = Math.min(this.t, cada - .7); if (this.t > cada && d < 1.95 && libre) { m.a = true; if (this.t > cada + .05) { m.a = false; this.t = 0; } } }   // un tajo rápido cada poco, siempre al mismo paso
    else if (k === 'rompe') m.g = yo.est !== 'rota' && !yo.sin;   // siempre en guardia
    else if (k === 'adelanta') { if (!libre && yo.est !== 'prepara' && yo.est !== 'carga') this.t = 0; if (this.t > 1.1 && d < 2.1) m.a = this.t < 2.25; if (this.t > 2.3) this.t = 0; }   // carga un fuerte, despacio y a la vista
    else if (k === 'amago') { this.ve = o.est === 'carga' || o.est === 'prepara' || o.est === 'fuerte' ? (this.ve || 0) + dt : 0; if (this.ve > .16) this.fue = .7; else this.fue -= dt; m.g = this.fue > 0; }   // se cubre en cuanto te ve cargar
    return m; }
}
// cuenta lo que pide la lección. antes: cómo estaba cada uno al empezar el paso
export class Cuenta {
  constructor(n) { this.n = n; this.metas = LECCIONES[n][1]; this.h = this.metas.map(() => 0); this.tp = 9; this.tc = 9; }
  suma(q) { const i = this.metas.findIndex(m => m[0] === q); if (i < 0 || this.h[i] >= this.metas[i][1]) return false; this.h[i]++; return true; }
  get hecha() { return this.h.every((v, i) => v >= this.metas[i][1]); }
  // yo: qué lado es quien aprende. Devuelve si ha contado algo
  mira(P, ev, yo, antes, dt = DT) { const o = 1 - yo; this.tp += dt; this.tc += dt; if (antes[yo] === 'carga') this.tc = 0; let si = false;
    for (const [q, j, x] of ev) { if (q === 'para' && j === yo) { this.tp = 0; si = this.suma('para') || si; } else if (q === 'toca' && j === o) { if (this.tp < R.rebote + .75) { this.tp = 9; si = this.suma('contesta') || si; } if (x === 'rapido' && ['carga', 'fuerte'].includes(antes[o])) si = this.suma('adelanta') || si; } else if (q === 'rota' && j === o && x === 'fuerte') si = this.suma('fuerte') || si;
      else if (q === 'patada' && j === o && x) { si = this.suma('estocada') || si; if (this.tc < R.empujon.golpe + .12) si = this.suma('amago') || si; } }
    return si; }
}
