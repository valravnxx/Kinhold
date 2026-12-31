// Llevar la carreta (lógica pura): quien va a pie tira del ronzal, el buey sigue al ronzal y la carreta sigue al buey. Medidas del puerto, en metros.
import { andaTierra, YM } from './puertos.js';
export const TIRO = 3.20, MORRO = .56, CUERDA = 2.0, LARGO = 1.36, VIA = .90, RUEDA = .70, PASO_BUEY = 1.28125, ANDAR = 1.02, RECULA = .42, H = 1 / 60;
const lim = (x, a, b) => Math.max(a, Math.min(b, x)), giroA = (a, b) => Math.atan2(Math.sin(b - a), Math.cos(b - a));
// lo que ocupa: [de lado, a lo largo desde el eje], ya descontado el radio de quien anda (.20)
const CUERPO = [...[-1, 1].flatMap(s => [[s * .94, 0], [s * .90, .5], [s * .90, -.5], [s * .52, -1.2], [s * .52, 1.2], [s * .40, 2.0], [s * .40, 2.8], [s * .47, 3.2]]), [0, 3.75], [0, -1.2]];
export class Tiro {
  constructor(P, { x, z, giro, kg = 0 }) { this.P = P; this.x = x; this.z = z; this.giro = giro; this.kg = kg; this.v = 0; this.s = 0; this.anda = 0; this.rueda = [0, 0]; this.tope = 0; this.tenso = 0; const m = this.morro(); this.guia = { x: m.x + Math.sin(giro + .5) * 1.0, z: m.z + Math.cos(giro + .5) * 1.0, y: YM, giro, v: 0 }; }
  punto(u, l, o = this) { const s = Math.sin(o.giro), c = Math.cos(o.giro); return { x: o.x + s * l + c * u, z: o.z + c * l - s * u }; }
  yugo(o) { return this.punto(0, TIRO, o); } morro(o) { return this.punto(0, TIRO + MORRO, o); }
  cabe(o) { for (const [u, l] of CUERPO) { const p = this.punto(u, l, o), q = andaTierra(this.P, { ...p, y: YM }, 0, 0); if (Math.hypot(q.x - p.x, q.z - p.z) > .012 || Math.abs(q.y - YM) > .22) return false; } return true; }
  mueve(v, s, dt) { const giro = this.giro + v * Math.sin(s) / TIRO * dt, l = v * Math.cos(s) * dt; return { giro, x: this.x + Math.sin(giro) * l, z: this.z + Math.cos(giro) * l, l }; }
  // dx, dz: hacia dónde quiere ir quien guía, de 0 a 1
  paso(dx, dz) {
    const g = this.guia, k = Math.min(1, Math.hypot(dx, dz)), dt = H, m = this.morro();
    // la persona
    if (k > .05) { let vx = dx * 1.5, vz = dz * 1.5; const rx = g.x - m.x, rz = g.z - m.z, d = Math.hypot(rx, rz) || 1, fuera = (vx * rx + vz * rz) / d;
      // con el ronzal tirante no se corre más que el buey
      this.tenso = lim((d - 1.15) / (CUERDA - 1.15), 0, 1); if (fuera > 0) { const tope = Math.max(.25, Math.abs(this.v)) + (1 - this.tenso) * 1.3, q = Math.min(1, tope / fuera); vx *= q; vz *= q; }
      const a = andaTierra(this.P, g, vx * dt, vz * dt), l = Math.hypot(a.x - g.x, a.z - g.z); g.x = a.x; g.z = a.z; g.y = a.y; g.v += (l / dt - g.v) * .2; if (l > 1e-4) g.giro += giroA(g.giro, Math.atan2(vx, vz)) * .14; } else { g.v += -g.v * .25; this.tenso = lim((Math.hypot(g.x - m.x, g.z - m.z) - 1.15) / (CUERDA - 1.15), 0, 1); }
    this.aparta(g); { const X = g.x - m.x, Z = g.z - m.z, d = Math.hypot(X, Z); if (d > CUERDA) { const a = andaTierra(this.P, g, -X / d * (d - CUERDA), -Z / d * (d - CUERDA)); g.x = a.x; g.z = a.z; g.y = a.y; } }
    // el buey: sigue al ronzal cuando se le separa; recula si se le empuja de frente
    const rx = g.x - m.x, rz = g.z - m.z, d = Math.hypot(rx, rz), y = this.yugo(), a = giroA(this.giro, Math.atan2(g.x - y.x, g.z - y.z)), de = giroA(this.giro, Math.atan2(rx, rz)), hacia = k > .05 ? dx * Math.sin(this.giro) + dz * Math.cos(this.giro) : 0;
    let q = 0, gs = lim(a * 1.25, -.86, .86); if (hacia < -.45 && Math.abs(de) < 1.35 && d < 1.0) { q = -RECULA; gs = lim(-a * 1.1, -.6, .6); } else if (d > 1.12 && Math.abs(de) < 1.9) q = ANDAR * lim((d - 1.12) / .55, 0, 1) * (k > .05 || d > 1.5 ? 1 : .0);
    this.s += lim(gs - this.s, -1.5 * dt, 1.5 * dt); const ac = 1.15 / (1 + this.kg / 1500); this.v += lim(q - this.v, -1.9 * dt, (q < 0 ? 1.9 : ac) * dt * (this.v < 0 && q > 0 ? 2 : 1)); if (q < 0) this.v = Math.max(this.v, q);
    if (Math.abs(this.v) < .004 && !q) this.v = 0; this.tope = Math.max(0, this.tope - dt);
    if (this.v) { let ya = null; for (const e of [0, .16, -.16, .34, -.34, .55, -.55]) { const s = lim(this.s + e, -.9, .9), o = this.mueve(this.v, s, dt), h = this.mueve(this.v, s, .30); if (this.cabe(o) && this.cabe(h)) { ya = [o, s, e]; break; } }
      // un roce de nada no lo para: se escurre de lado, a dos dedos por segundo
      if (!ya) for (const l of [.0016, -.0016, .004, -.004]) { const o = this.mueve(this.v, this.s, dt); o.x += Math.cos(o.giro) * l; o.z -= Math.sin(o.giro) * l; if (this.cabe(o)) { ya = [o, this.s, 0]; this.v = Math.min(this.v, .45); break; } }
      if (!ya) { this.v *= .8; if (Math.abs(this.v) < .05) { this.v = 0; if (q) this.tope = .5; } }
      else { const [o, s, e] = ya; if (e) this.s += e * .08; const w = (o.giro - this.giro); this.x = o.x; this.z = o.z; this.giro = o.giro; this.anda += this.v * dt; this.rueda[0] += (o.l - w * VIA) / RUEDA; this.rueda[1] += (o.l + w * VIA) / RUEDA; } }
  }
  // quien guía no atraviesa ni al buey ni la carreta
  aparta(g) { const s = Math.sin(this.giro), c = Math.cos(this.giro), X = g.x - this.x, Z = g.z - this.z, u = c * X - s * Z, l = s * X + c * Z, fr = (a, b, w) => { if (l > a && l < b && Math.abs(u) < w) { const e = w - Math.abs(u), f = Math.min(l - a, b - l); let U = u, L = l; if (e < f) U = (u < 0 ? -1 : 1) * w; else L = l - a < b - l ? a : b; const q = andaTierra(this.P, g, c * (U - u) + s * (L - l), -s * (U - u) + c * (L - l)); g.x = q.x; g.z = q.z; } }; fr(-1.7, 1.7, 1.42); fr(1.5, 3.62, .80); fr(3.3, TIRO + MORRO + .42, .46); }
}
// un vecino que se sabe el camino: anda de punto en punto por delante del buey
export class Vecino { constructor(t, C) { this.t = t; this.C = C; this.i = 0; }
  manda() { const g = this.t.guia, C = this.C; while (this.i < C.length - 1 && Math.hypot(C[this.i][0] - g.x, C[this.i][1] - g.z) < 1.3) this.i++; const m = this.t.morro(), dm = Math.hypot(g.x - m.x, g.z - m.z), x = C[this.i][0] - g.x, z = C[this.i][1] - g.z, d = Math.hypot(x, z); if (d < .3) return [0, 0]; const k = dm > 1.85 ? .5 : .8; return [x / d * k, z / d * k]; } }
