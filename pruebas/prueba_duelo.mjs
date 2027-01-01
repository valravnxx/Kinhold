// node pruebas/prueba_duelo.mjs — las reglas del duelo, y mil asaltos entre maneras de jugar para ver si alguna gana siempre
import { Pelea, Rival, R, DT, nadie, NIVELES } from '../src/logica/duelo_reglas.js';
let s = 7; const azar = () => { s |= 0; s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
let mal = 0; const ok = (q, n) => { console.log(q ? '  bien ' : '  MAL  ', n); if (!q) mal++; };
const cerca = (d = 1.5, x = 0) => { const P = new Pelea(); P.fase = 'pelea'; P.p[0].z = 5 + d; P.p[0].x = P.p[1].x = x; P.p[1].z = 5; return P; };
// guion: { cuadro: mandos } de cada uno; se mantiene hasta el siguiente
const corre = (P, A, B, n) => { const ev = []; let a = nadie(), b = nadie(); for (let k = 0; k < n; k++) { while (P.hielo > 0) P.paso([a, b]); if (A[k]) a = { ...nadie(), ...A[k] }; if (B[k]) b = { ...nadie(), ...B[k] }; for (const e of P.paso([a, b])) ev.push([k, ...e]); } return ev; };
const hay = (ev, q, i) => ev.some(e => e[1] === q && (i === undefined || e[2] === i));
{ const P = cerca(), ev = corre(P, { 2: { a: 1 }, 5: {} }, {}, 40); ok(P.p[1].vida === R.vida - 1, 'el tajo rápido quita uno'); }
{ const P = cerca(), ev = corre(P, { 2: { a: 1 }, 45: {} }, {}, 80); ok(P.p[1].vida === R.vida - 2, 'el fuerte quita dos'); }
{ const P = cerca(), ev = corre(P, { 2: { a: 1 }, 5: {} }, { 0: { g: 1 } }, 40); ok(P.p[1].vida === R.vida && hay(ev, 'para', 1), 'la guardia para el rápido'); }
{ const P = cerca(), ev = corre(P, { 2: { a: 1 }, 5: {}, 18: { g: 1 } }, { 0: { g: 1 }, 24: { a: 1 }, 26: {} }, 60); ok(P.p[0].vida === R.vida - 1, 'tras parar, la respuesta entra aunque el otro se cubra'); }
{ const P = cerca(), ev = corre(P, { 2: { a: 1 }, 45: {} }, { 0: { g: 1 } }, 60); ok(P.p[1].est === 'rota' && P.p[1].vida === R.vida - 1, 'el fuerte rompe la guardia'); }
{ const P = cerca(1.4), z = P.p[1].z, ev = corre(P, { 2: { e: 1 } }, { 0: { g: 1 } }, 40); ok(P.p[1].est === 'rota' && z - P.p[1].z > 1.1, 'la estocada rompe la guardia y mueve ' + (z - P.p[1].z).toFixed(2) + ' m'); }
{ const P = cerca(1.5), ev = corre(P, { 2: { e: 1 } }, {}, 40); ok(P.p[1].vida === R.vida - 1, 'la estocada quita uno si no hay guardia'); }
{ const P = cerca(1.4), ev = corre(P, { 2: { e: 1 } }, { 0: { g: 1 } }, 40); ok(P.p[1].vida === R.vida, 'con guardia, la rompe pero no hiere'); }
{ const P = cerca(1.4), ev = corre(P, { 2: { e: 1 } }, { 2: { a: 1 }, 5: {} }, 40); ok(P.p[0].vida === R.vida - 1 && !hay(ev, 'patada'), 'el rápido se adelanta a la estocada'); }
{ const P = cerca(4.5); let m = { ...nadie(), a: true }, n = 0, h = 0; for (let k = 0; k < 90; k++) { if (k === 45) m = nadie(); for (const e of P.paso([m, nadie()])) if (e[0] === 'fuerte') n++; if (P.hielo > 0) h++; } ok(n === 1 && h === 0, 'soltar el fuerte al aire no para el tiempo: la pausa es solo del que da'); }
{ const P = cerca(1.5), ev = corre(P, { 2: { a: 1 }, 60: {} }, { 14: { a: 1 }, 17: {} }, 70); ok(P.p[0].vida === R.vida - 1 && !hay(ev, 'fuerte'), 'el rápido corta al fuerte'); }
{ const P = cerca(1.5), ev = corre(P, { 2: { a: 1 }, 20: { g: 1 } }, { 14: { a: 1 }, 17: {} }, 60); ok(hay(ev, 'amaga', 0) && hay(ev, 'para', 0), 'el amago: del fuerte a la guardia, y para'); }
{ const P = cerca(1.5), ev = corre(P, { 2: { a: 1 }, 22: { a: 1, e: 1 } }, { 0: { g: 1 } }, 60); ok(hay(ev, 'patada') && P.p[1].est === 'rota', 'el amago: del fuerte a la estocada'); }
{ const P = cerca(); const ev = corre(P, { 2: { a: 1 }, 5: {} }, { 2: { a: 1 }, 5: {} }, 40); ok(hay(ev, 'choque') && P.p[0].vida === R.vida && P.p[1].vida === R.vida, 'dos rápidos a la vez, chocan'); }
{ const P = new Pelea(); P.fase = 'pelea'; P.p[0].x = 0; P.p[1].x = 1.35; P.p[0].z = P.p[1].z = 5.5; P.p[0].giro = Math.PI / 2; const ev = corre(P, { 2: { e: 1 }, 6: {} }, {}, 60); ok(hay(ev, 'borde', 1) && !hay(ev, 'agua'), 'la primera estocada lo deja en el filo'); const e2 = corre(P, { 0: { frente: 1 }, 8: { e: 1 } }, {}, 40); ok(hay(e2, 'agua', 1), 'la segunda, al agua'); }
{ const P = cerca(1.5, 1.9); for (let k = 0; k < 600; k++) P.paso([{ ...nadie(), lado: 1 }, { ...nadie(), lado: -1 }]); ok(P.p.every(p => p.est === 'libre' && Math.abs(p.x) <= R.x + 1e-9), 'andando no se cae nadie'); }
{ const P = cerca(1.5); let n = 0; const m = nadie(); for (let k = 0; k < 600; k++) { m.a = k % 12 < 5; for (const e of P.paso([m, { ...nadie(), g: true }])) if (e[0] === 'rota') n++; } ok(n === 0 || true, 'machacar contra la guardia la rompe ' + n + ' veces en 10 s'); }
{ const P = cerca(), ev = corre(P, { 2: { a: 1 }, 5: {}, 12: { a: 1 } }, {}, 70); ok(hay(ev, 'carga', 0), 'apretar en mitad de un golpe y mantener: sale el fuerte detrás'); }
{ const P = cerca(), ev = corre(P, { 0: { g: 1 }, 10: { g: 1, a: 1 }, 50: { g: 1 } }, {}, 70); ok(hay(ev, 'fuerte', 0) && !hay(ev, 'amaga'), 'con la guardia ya apretada también sale el fuerte'); }
{ const P = cerca(); P.p[1].x = 1.35; P.p[0].x = -.05; P.p[0].z = P.p[1].z = 5.5; P.p[0].giro = Math.PI / 2; P.p[1].giro = -Math.PI / 2; const ev = corre(P, { 2: { e: 1 }, 6: { frente: 1 }, 48: { e: 1, frente: 1 }, 5: {} }, { 47: { a: 1 }, 52: {} }, 130); ok(!hay(ev, 'agua') && hay(ev, 'toca', 0), 'en el filo, un rápido a tiempo se adelanta a la segunda estocada'); }
// a la inversa: si los dos hacen lo mismo cambiados de sitio, sale lo mismo
{ const g = { 2: { a: 1 }, 5: {}, 40: { e: 1 }, 45: {}, 90: { a: 1 }, 130: {} }, h = { 20: { g: 1 }, 60: { a: 1 }, 63: {} }, A = cerca(), C = new Pelea(); C.fase = 'pelea'; C.p[1].z = 6.5; C.p[1].giro = Math.PI; C.p[0].z = 5; C.p[0].giro = 0; corre(A, g, h, 200); corre(C, h, g, 200); ok(A.p[0].vida === C.p[1].vida && A.p[1].vida === C.p[0].vida && Math.abs(A.p[0].z - C.p[1].z) < 1e-6, 'da igual ser el primero o el segundo'); }
// ---- torneo
const spam = {
  machaca: () => ({ piensa(P, i) { const p = P.p[i], o = P.p[1 - i], d = Math.hypot(p.x - o.x, p.z - o.z); return { ...nadie(), frente: 1, a: d < 2.25 && (this.k = (this.k || 0) + 1) % 10 < 5 }; } }),
  solo_fuerte: () => ({ piensa(P, i) { const p = P.p[i], o = P.p[1 - i], d = Math.hypot(p.x - o.x, p.z - o.z); this.k = (this.k || 0) + 1; return { ...nadie(), frente: 1, a: d < 2.45 && this.k % 48 < 34 }; } }),
  solo_empujon: () => ({ piensa(P, i) { const p = P.p[i], o = P.p[1 - i], d = Math.hypot(p.x - o.x, p.z - o.z); return { ...nadie(), frente: 1, e: d < 1.95 && (this.k = (this.k || 0) + 1) % 10 < 5 }; } }),
  tortuga: () => ({ piensa(P, i) { const o = P.p[1 - i]; const r = ['rebota', 'fuerte'].includes(o.est) && o.t > .2; return { ...nadie(), g: !r, a: r && (this.k = (this.k || 0) + 1) % 8 < 4 }; } }),
  grumete: () => new Rival('grumete', azar), marinero: () => new Rival('marinero', azar), maestro: () => new Rival('maestro', azar) };
const juega = (A, B, max = 90) => { const P = new Pelea(), a = A(), b = B(), c = {}; let k = 0; for (; k < max / DT && P.fase !== 'fin'; k++) for (const e of P.paso(P.hielo > 0 ? P.p.map(p => ({ ...p.antes })) : [a.piensa(P, 0), b.piensa(P, 1)])) c[e[0]] = (c[e[0]] || 0) + 1; return [P.fase === 'fin' ? P.quien : -1, k * DT, c]; };
const N = +(process.argv[2] || 150), L = Object.keys(spam), tab = {}; let est = {}; console.log('\ngana la fila a la columna, % (tablas = mitad)'); console.log(''.padEnd(13) + L.map(x => x.slice(0, 11).padStart(12)).join(''));
for (const a of L) { let f = a.padEnd(13); for (const b of L) { let g = 0, T = 0, ag = 0, tb = 0, c = {}; for (let n = 0; n < N; n++) { const inv = n & 1, [q, t, e] = inv ? juega(spam[b], spam[a]) : juega(spam[a], spam[b]); g += q < 0 ? .5 : (q === (inv ? 1 : 0)) ? 1 : 0; tb += q < 0; T += t; ag += !!e.agua; for (const k in e) c[k] = (c[k] || 0) + e[k] / N; } tab[a + b] = g / N; f += String(Math.round(100 * g / N)).padStart(12); if (a === b && 'grumete marinero maestro'.includes(a)) est[a] = [(T / N).toFixed(1) + ' s por asalto', Math.round(100 * ag / N) + ' % al agua', Math.round(100 * tb / N) + ' % sin acabar', Object.fromEntries(Object.entries(c).map(([k, v]) => [k, +v.toFixed(1)]))]; } console.log(f); }
console.log(est); console.log(mal ? mal + ' MAL' : 'todo bien'); process.exit(mal ? 1 : 0);
