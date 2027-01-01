// Calar la red por la popa (lógica pura): dos cabos que tienen que salir a la par. La ejecuta quien juega y la repite el servidor con lo que ha hecho su mano.
const lim = (x, a, b) => Math.max(a, Math.min(b, x)), mez = (a, b, k) => a + (b - a) * k;
export const DENTRO = 1.05, VEL = .52, PANO = 2.4, TUERCE = .62, AVISA = .34, TWD = .38, FUERA = .50, DESCANSO = [3.0, 2.5, 2.1];
// ---- la cuenta, sin dibujo
export class Calada {
  constructor(n, nivel, azar = Math.random) { Object.assign(this, { n, nivel, azar, t: 0, fase: 'boya', corre: 0, sigma: 0, fuera: 0, mano: null, vueltas: [], lios: [], faltas: new Set(), panos: [], avisos: [], tira: 0, estira: 0, fa: azar() * 6, sg: azar() < .5 ? -1 : 1, vel: 0, ds: 0, pisa: 0, harta: false, lia: 0, giro: 1, racha: { s: 0, t: 2.6, ult: 0 } }); this.largo = n * PANO; const q = [1, 2, 3][nivel] ?? 2; for (let i = 0; i < q; i++) this.lios.push({ m: PANO * (.75 + (i + .15 + azar() * .5) * (n - 1.3) / q), lado: i % 2 ? 1 : -1, a: null, est: 'dentro', k: 0 }); }
  // m: metros de red desde el principio; d: metros por fuera de la regala
  d(m) { return this.corre - m; }
  // De vez en cuando la popa da un tirón y un cabo se adelanta poco a poco. Apretar sobre él lo iguala y ahí se queda: frenar nunca lo pasa al otro lado.
  // La vuelta se va formando a la vista y se deshace si se frena a tiempo; solo cuando se completa ya no tiene arreglo.
  paso(dt) { this.t += dt; if (this.fase === 'corre') { const f = this.mano, x = f ? lim(f.x, -1, 1) : 0, cen = f ? 1 - Math.abs(x) : 0, V = VEL * (1 + .06 * Math.sin(this.t * .9 + this.fa)) * (1 - .42 * cen); this.vel = mez(this.vel, V, 1 - Math.exp(-dt * 3)); this.corre += this.vel * dt;
      const r = this.racha, lio = this.lios.some(l => l.est === 'corre'); if (lio) { r.s = 0; r.t = Math.max(r.t, 1.3); }   // nunca las dos cosas a la vez
      if ((r.t -= dt) <= 0) { if (r.s) { r.s = 0; r.t = DESCANSO[this.nivel] * (.9 + this.azar() * .5); } else { r.s = r.ult && this.azar() < .65 ? -r.ult : this.azar() < .5 ? -1 : 1; r.ult = r.s; r.t = 3.6 + this.azar() * 1.8; } }
      const ade = Math.abs(this.sigma) > .05 ? Math.sign(this.sigma) : 0, lado = Math.abs(x) > .06 ? Math.sign(x) : 0, bien = lado && (ade ? lado === ade : r.s !== -lado); const meta = bien ? 0 : r.s * [.62, .70, .78][this.nivel]   , ritmo = bien ? 3.2 : r.s ? .62 : .9, quiere = (meta - this.sigma) * ritmo; this.ds = mez(this.ds, lim(quiere, -.75, .75), 1 - Math.exp(-dt * 7)); this.sigma += this.ds * dt; if (bien && r.s === lado && Math.abs(this.sigma) < .06) { r.s = 0; r.t = DESCANSO[this.nivel] * (1 + this.azar() * .45); } if (bien && ade && this.sigma * ade < 0) { this.sigma = 0; this.ds = 0; }   // igualado: se acabó ese tirón y hay un descanso de verdad
      if (lado && !r.s && (this.pisa += dt) < 1.6) r.t = Math.max(r.t, 1.7); else if (!lado) this.pisa = 0;   // soltar tarde no castiga
      const e = Math.abs(this.sigma) - AVISA; if (bien) this.lia = Math.max(0, this.lia - dt * 1.3); else if (e > 0 && !this.harta && this.corre + TWD < this.largo - .25) { this.giro = Math.sign(this.sigma); this.lia = Math.min(1, this.lia + dt * (.30 + .55 * e / .3)); } else { this.lia = Math.max(0, this.lia - dt * 1.1); if (e < -.10) this.harta = false; }
      if (this.lia >= 1) { this.vueltas.push({ m: this.corre + TWD, s: this.giro }); this.lia = 0; this.harta = true; this.falta(this.corre + TWD); this.avisos.push({ q: 'vuelta' }); r.s = 0; r.t = 3.6; }
      for (const l of this.lios) { const d = this.d(l.m); if (l.est === 'dentro' && d > -DENTRO - .15) l.est = 'corre'; else if (l.est === 'corre' && d > FUERA && !l.mano) { l.est = 'fuera'; this.falta(l.m); this.avisos.push({ q: 'lio', l }); } }
      // La bola de cada paño: roja solo si en ese trozo de red hay una vuelta completa o un enganche que se fue al agua, y en el momento en que pasa. Lo que se arregla a tiempo es verde.
      while (this.panos.length < this.n && (this.corre > (this.panos.length + 1) * PANO + FUERA + .05 || this.corre >= this.largo)) { const q = this.faltas.has(this.panos.length) ? .25 : 1; this.panos.push(q); this.avisos.push({ q: 'pano', v: q }); }
      if (this.corre >= this.largo) { this.fase = 'estira'; this.mano = null; this.avisos.push({ q: 'estira' }); } }
    else if (this.fase === 'estira') { this.vel = mez(this.vel, .10, 1 - Math.exp(-dt * 1.2)); this.corre += this.vel * dt * (1 - this.estira); this.estira = Math.min(1, this.estira + dt / 6.5); this.sigma *= Math.exp(-dt * .8); this.lia = Math.max(0, this.lia - dt); }
    else if (this.fase === 'fin') { this.vel = mez(this.vel, VEL, 1 - Math.exp(-dt)); this.corre += this.vel * dt; } }
  falta(m) { this.faltas.add(Math.min(this.n - 1, Math.floor(m / PANO))); this.avisos.push({ q: 'pano', v: .25 }); }
  libra(l) { l.est = 'libre'; this.avisos.push({ q: 'libre', l }); }
  get calidad() { return this.panos.reduce((a, b) => a + b, 0) / (this.panos.length || 1) * (.55 + .45 * this.estira0); }
}
