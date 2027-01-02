// Kinhold 2 — pintar tu barco (lógica pura): por partes, cada una con su pigmento y su mezcla. La pintura no cambia nada más que cómo se ve.
// valravnx, 31 dic 2026, 18:27: «le podrás hacer pinturas», y la personalización del barco es extremadamente importante; 1 ene 2027, 21:50: «sí, seguimos».
// El orden de ZONAS es el del modelo (arte/cuter2/base.py, ZONA). LOS PIGMENTOS, LAS PARTES Y LOS PRECIOS SON DE CLAUDE Y PROVISIONALES.
export const ZONAS = ['costado', 'franja', 'amura', 'dentro', 'portas', 'popa', 'regala'];
// los que había hacia 1710: su nombre, lo que cuesta pintar UNA parte con él y el color. Mil reales como poco, cada parte (valravnx, 2 ene 2027: «mínimo 900 o 1000, cada parte»; la personalización no se puede pagar entera con un viaje). Los de tierra y de hollín, baratos; los que vienen de lejos o se hacen con veneno, caros
export const PIGMENTOS = { almagre: ['Almagre', 1000, '#8a3322'], ocre: ['Ocre', 1000, '#b98332'], sombra: ['Tierra de sombra', 1000, '#5b4130'], humo: ['Negro de humo', 1000, '#232326'], tverde: ['Tierra verde', 1200, '#56703f'], albayalde: ['Blanco de plomo', 1400, '#d9d3c0'], anil: ['Añil', 1700, '#333f58'], cardenillo: ['Cardenillo', 2000, '#2f7464'], bermellon: ['Bermellón', 2400, '#b5331f'], prusia: ['Azul de Prusia', 3000, '#104873'] };
// con blanco, tal cual o con negro
export const MEZCLAS = ['clara', 'pura', 'oscura'], DECAPA = 300;   // DECAPA: dejar una parte en su madera
// al negro no se le echa más negro, ni al blanco más blanco
export const mezclasDe = p => MEZCLAS.filter(m => !(p === 'humo' && m === 'oscura' || p === 'albayalde' && m === 'clara'));
export const valePinta = v => { if (v === null) return true; if (typeof v !== 'string') return false; const [p, m, x] = v.split(':'); return x === undefined && Object.hasOwn(PIGMENTOS, p) && mezclasDe(p).includes(m); };
export const cuesta = (antes, nueva) => ZONAS.reduce((s, z) => { const a = antes?.[z] || null, b = nueva[z] === undefined ? a : nueva[z]; return s + (a === b ? 0 : (b === null ? DECAPA : PIGMENTOS[b.split(':')[0]][1])); }, 0);
export const limpiaPinta = q => Object.fromEntries(ZONAS.filter(z => q && typeof q === 'object' && q[z] && valePinta(q[z])).map(z => [z, q[z]]));
// el color de verdad, en luz lineal: el pigmento y lo que se le eche
const lin = h => [1, 3, 5].map(i => { const v = parseInt(h.slice(i, i + 2), 16) / 255; return v <= .04045 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4; });
const BLANCO = lin('#dcd6c6'), NEGRO = lin('#1b1a1b');
// el blanco aclara sin apagar el color, como al mezclar pintura de verdad; el negro lo apaga
export const colorDe = v => { const [p, m] = v.split(':'), c = lin(PIGMENTOS[p][2]), con = m === 'clara' ? BLANCO : NEGRO, k = m === 'pura' ? 0 : m === 'clara' ? .5 : p === 'albayalde' ? .45 : .5; return c.map((x, i) => m === 'clara' ? Math.max(.004, x) ** (1 - k) * con[i] ** k : x + (con[i] - x) * k); };
export const cssDe = v => '#' + colorDe(v).map(x => Math.round(255 * (x <= .0031308 ? x * 12.92 : 1.055 * x ** (1 / 2.4) - .055)).toString(16).padStart(2, '0')).join('');
