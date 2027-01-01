// Separar y salar: la cuenta, sin nada que ver con lo que se dibuja. Cada pez va al cesto del fresco o a la mesa: cabeza fuera, abierto por el lomo, sal y al cajón.
const lim = (x, a, b) => Math.max(a, Math.min(b, x));
export const TR = 24, GX = 26, GY = 22, FRESCOS = 3, ECHA = .80;   // tramos del corte; casillas de la carne; lo que cabe en el cesto; cuánta carne hay que cubrir
export const CORTE = { sama: .335, mero: .340, vieja: .330, caballa: .290 }, FINC = .852;   // los mismos de abierto.py
// las casillas de carne que hay de verdad: a lo largo (x, 0-1) y a lo ancho (y, de -1, el lado que se abre, a 1, el de abajo)
export class Sala {
  constructor(tipos) { this.peces = tipos.map((tipo, i) => ({ i, tipo, est: 'cola', fase: 'entero', corte: new Float32Array(TR), sal: null, echada: 0 })); this.mesa = null; this.avisos = []; }
  get cola() { return this.peces.filter(p => p.est === 'cola'); } get frescos() { return this.peces.filter(p => p.est === 'fresco'); } get salados() { return this.peces.filter(p => p.est === 'cajon'); }
  get fin() { return this.peces.every(p => p.est === 'fresco' || p.est === 'cajon'); }
  // adónde puede ir un pez, y qué pasa al dejarlo
  deja(p, donde) {
    if (donde === 'fresco') { if (p.fase !== 'entero') { this.avisos.push({ q: p.fase === 'salado' ? 'yasalado' : 'abierto', p }); return false; } if (this.frescos.length >= FRESCOS) { this.avisos.push({ q: 'lleno', p }); return false; } if (this.mesa === p) this.mesa = null; p.est = 'fresco'; p.orden = this.frescos.length - 1; this.avisos.push({ q: 'fresco', p }); return true; }
    if (donde === 'mesa') { if (this.mesa && this.mesa !== p) { this.avisos.push({ q: this.mesa.fase === 'salado' ? 'antes' : 'ocupada', p }); return false; } this.mesa = p; p.est = 'mesa'; this.avisos.push({ q: 'mesa', p }); return true; }
    if (donde === 'cajon') { if (p.fase !== 'salado') { this.avisos.push({ q: p.fase === 'abierto' ? 'sinsal' : 'entero', p }); return false; } this.mesa = null; p.est = 'cajon'; p.orden = this.salados.length - 1; this.avisos.push({ q: 'cajon', p }); return true; }
    return false; }
  cabeza(p) { if (p.fase !== 'entero') return; p.fase = 'descabezado'; this.avisos.push({ q: 'cabeza', p }); }
  // la navaja por el lomo: x0 y x1, de la nuca (0) a la cola (1). Vale en los dos sentidos y a trozos
  abre(p, x0, x1) { if (p.fase !== 'descabezado') return; const a = Math.floor(lim(Math.min(x0, x1), 0, .999) * TR), b = Math.floor(lim(Math.max(x0, x1), 0, .999) * TR); for (let i = a; i <= b; i++) p.corte[i] = 1; if (this.cortado(p) >= .87) { p.corte.fill(1); p.fase = 'abierto'; p.sal = new Float32Array(GX * GY); this.avisos.push({ q: 'abre', p }); } }
  cortado(p) { let n = 0; for (const c of p.corte) n += c; return n / TR; }
  // un puñado que cae: x, a lo largo (0-1); y, a lo ancho (-1 a 1); r, en lo mismo
  echa(p, x, y, r = .11, k = .5) { if (p.fase !== 'abierto' || x < -.05 || x > 1.05 || Math.abs(y) > 1.05) return false; const cx = x * GX - .5, cy = (y + 1) / 2 * GY - .5, rx = r * GX, ry = r * GY * .9; for (let j = Math.max(0, Math.floor(cy - ry)); j <= Math.min(GY - 1, Math.ceil(cy + ry)); j++) for (let i = Math.max(0, Math.floor(cx - rx)); i <= Math.min(GX - 1, Math.ceil(cx + rx)); i++) { const q = ((i - cx) / rx) ** 2 + ((j - cy) / ry) ** 2; if (q < 1) p.sal[j * GX + i] = Math.min(1, p.sal[j * GX + i] + k * (1 - q)); } p.echada += k; if (this.cubierto(p) >= ECHA) { p.fase = 'salado'; this.avisos.push({ q: 'salado', p }); } return true; }
  cubierto(p) { if (!p.sal) return 0; let n = 0; for (const s of p.sal) n += s > .22; return n / p.sal.length; }
}
