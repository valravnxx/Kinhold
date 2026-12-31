// Kinhold 2 — las calidades y lo que quita cada una. Una sola tabla: aquí se decide qué se dibuja en cada aparato.
// dpr: puntos por píxel. malla: la del mar. sombra: lado del mapa de sombras (0: sin sombras). cs: cada cuántos cuadros se rehacen las sombras en tierra y amarrado (navegando, siempre todos).
// olas: cada cuántos cuadros se calcula cada grupo de olas. ms: suavizado de bordes. tex: lado máximo de las texturas del pueblo; ropa: el de las de personas y modelos (0: enteras).
// aire, maqueta: haces de luz y desenfoque. rel: relieve de las texturas del pueblo. tri: parte de los triángulos que se dejan en casas, barco y puerto.
// cartel: metros desde la plaza a partir de los que un árbol es una lámina pintada. menudo: metros a los que el pueblo deja de dibujar lo pequeño.
export const CAL = {
  minima: { dpr: .85, malla: 40, sombra: 0, cs: 1, olas: [2, 2, 4], ms: 0, veg: .3, tex: 512, ropa: 512, aire: 0, maqueta: 0, rel: 0, tri: .28, cartel: 30, menudo: 45, simple: 1, suelo: .65, gente: 3, cuerpo: 2.6, puerto: 1600 },
  baja: { dpr: 1.1, malla: 56, sombra: 1024, cs: 2, olas: [1, 1, 3], ms: 2, veg: .45, tex: 512, ropa: 1024, aire: 0, maqueta: 0, rel: 1, tri: .55, cartel: 60, menudo: 90, simple: 1, suelo: .6, gente: 4, puerto: 2600 },
  media: { dpr: 1.25, malla: 80, sombra: 2048, cs: 1, olas: [1, 1, 2], ms: 4, veg: .75, tex: 0, aire: 1, maqueta: 1, rel: 1, tri: 1, cartel: 0, menudo: 0, simple: 0, suelo: .6, gente: 7, puerto: 4200 },
  alta: { dpr: 1.75, malla: 96, sombra: 3072, cs: 1, olas: [1, 1, 1], ms: 4, veg: 1, tex: 0, aire: 1, maqueta: 1, rel: 1, tri: 1, cartel: 0, menudo: 0, simple: 0, suelo: .6, gente: 10, puerto: 4200 },
  ultra: { dpr: 2.5, malla: 128, sombra: 4096, cs: 1, olas: [1, 1, 1], ms: 8, veg: 1, tex: 0, aire: 1, maqueta: 1, rel: 1, tri: 1, cartel: 0, menudo: 0, simple: 0, suelo: .6, gente: 14, puerto: 4200 } };
// la primera vez, según el aparato; en cuanto alguien elige una, manda la suya
export function calidadDe(tactil) {
  const nu = navigator.hardwareConcurrency || 4, mem = navigator.deviceMemory || 0; let placa = ''; try { const g = document.createElement('canvas').getContext('webgl2', { powerPreference: 'high-performance' }), i = g.getExtension('WEBGL_debug_renderer_info'); placa = String(g.getParameter(i ? i.UNMASKED_RENDERER_WEBGL : g.RENDERER)); g.getExtension('WEBGL_lose_context')?.loseContext(); } catch {}
  if (tactil) return (!/Apple/i.test(placa) && nu <= 4) || (mem && mem <= 4) || /Mali-(G5|G3|T|4)|Adreno \(TM\) [2-5]\d\d|Adreno \(TM\) 6[01]\d|PowerVR (Rogue|SGX|B-)/i.test(placa) ? 'minima' : 'baja';
  if (/SwiftShader|llvmpipe|Basic Render/i.test(placa) || (mem && mem <= 2)) return 'minima';
  if (/NVIDIA|GeForce|Radeon (RX|Pro)|\bArc\b/i.test(placa)) return nu <= 4 || (mem && mem <= 4) || /\b(GT|GTS|GTX|MX|NVS) ?[1-9]\d{2}M?\b|Quadro [KM]?\d{3}\b/i.test(placa) ? 'media' : 'alta';
  if (/Intel(?!.*Arc)|UHD|Iris|Vega \d\b|Radeon(\(TM\))? Graphics|Mali|Adreno/i.test(placa) || (mem && mem <= 4) || nu <= 4) return 'baja';
  return 'alta';
}
