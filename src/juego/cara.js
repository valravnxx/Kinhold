// Caras: la misma cabeza (mismos puntos, costuras, ojos y párpados) con otra forma. Cada cara trae cuánto se mueve cada punto de la piel y una imagen vista de
// frente con lo que no cabe en los puntos: pliegues, arrugas y labios. R y G, la pendiente de la piel a lo ancho y a lo alto; B, lo hundido; A, dónde vale.
// La barba y el pelo siguen a la piel que tienen debajo.
const X0 = -.08, X1 = .08, Y0 = .68, Y1 = .92;
// La cara, con más puntos (solo la malla de cerca). Los triángulos viejos conservan su número, porque la ropa los esconde por número; los nuevos van al final.
export function afina(T, g, d) {
  const [n0, n, t0, nt] = new Uint32Array(d, 0, 4), k = n - n0; if (g.attributes.position.count !== n0 || g.index.count !== t0 * 3) throw Error('la malla de la piel ha cambiado: hay que rehacer fina.bin'); let c = 16; const f = m => { const a = new Float32Array(d, c, k * m); c += k * m * 4; return a; }, P = f(3), N = f(3), U = f(2), W = f(4), J = new Uint32Array(d, c, k * 4); c += k * 16; const I = new Uint32Array(d, c, nt * 3), G = new T.BufferGeometry();
  const mete = (q, mas, A) => { const a = g.attributes[q], m = a.itemSize, r = new A(n * m); for (let i = 0; i < n0; i++) for (let j = 0; j < m; j++) r[i * m + j] = a.getComponent(i, j); r.set(mas, n0 * m); G.setAttribute(q, new T.BufferAttribute(r, m)); };
  mete('position', P, Float32Array); mete('normal', N, Float32Array); mete('uv', U, Float32Array); mete('skinWeight', W, Float32Array); mete('skinIndex', J, Uint16Array); G.setIndex(new T.BufferAttribute(n < 65536 ? Uint16Array.from(I) : I.slice(), 1)); Object.assign(G.userData, g.userData); return { geo: G, mas: (nt - t0) * 3 };
}
// quién tiene más cerca cada punto: los de la cara, repartidos por casillas de un centímetro
const LADO = .01, casillas = new WeakMap(); function reparte(P, n) { let m = casillas.get(P); if (m) return m; m = new Map(); for (let i = 0; i < n; i++) { const k = lugar(Math.floor(P[i * 3] / LADO), Math.floor(P[i * 3 + 1] / LADO), Math.floor(P[i * 3 + 2] / LADO)); (m.get(k) || m.set(k, []).get(k)).push(i); } casillas.set(P, m); return m; } const lugar = (x, y, z) => ((x + 512) * 1024 + y + 512) * 1024 + z + 512;
// la misma malla con esa cara. g0 no se toca
export function ponCara(T, g0, n, { ver, P, R, N }) {
  const a = g0.attributes, nv = a.position.count, piel = n.startsWith('piel'), geo = new T.BufferGeometry(), q = new Float32Array(nv * 3), m = new Float32Array(nv * 3), K = 6, bi = new Int32Array(K), bd = new Float64Array(K), C = reparte(P, ver); for (const k in a) geo.setAttribute(k, a[k]); geo.setIndex(g0.index); Object.assign(geo.userData, g0.userData, { cara: 1 });
  for (let i = 0; i < nv; i++) { const x = a.position.getX(i), y = a.position.getY(i), z = a.position.getZ(i); q.set([x, y, z], i * 3); m.set([a.normal.getX(i), a.normal.getY(i), a.normal.getZ(i)], i * 3); if (y < .62 || z < -.08) continue;
    bd.fill(1e9); const cx = Math.floor(x / LADO), cy = Math.floor(y / LADO), cz = Math.floor(z / LADO); for (let r = 0; r < 40 && !(bd[K - 1] <= ((r - 1) * LADO) ** 2); r++) for (let u = -r; u <= r; u++) for (let v = -r; v <= r; v++) { const canto = Math.abs(u) === r || Math.abs(v) === r; for (let w = -r; w <= r; w += canto || !r ? 1 : 2 * r) { const l = C.get(lugar(cx + u, cy + v, cz + w)); if (l) for (const j of l) { const d = (P[j * 3] - x) ** 2 + (P[j * 3 + 1] - y) ** 2 + (P[j * 3 + 2] - z) ** 2; if (d >= bd[K - 1]) continue; let t = K - 1; while (t > 0 && bd[t - 1] > d) { bd[t] = bd[t - 1]; bi[t] = bi[t - 1]; t--; } bd[t] = d; bi[t] = j; } } }
    const s = piel ? 1e-4 : .004 + Math.sqrt(bd[0]); let sw = 0, r = [0, 0, 0], u = [0, 0, 0]; for (let t = 0; t < K; t++) { const w = piel ? 1 / (bd[t] + 1e-10) : Math.exp(-bd[t] / (s * s)); sw += w; for (let k = 0; k < 3; k++) { r[k] += R[bi[t] * 3 + k] * w; u[k] += N[bi[t] * 3 + k] * w; } }
    for (let k = 0; k < 3; k++) q[i * 3 + k] += r[k] / sw; if (piel && Math.hypot(...r) / sw > 1e-5) { const l = Math.hypot(...u) || 1; for (let k = 0; k < 3; k++) m[i * 3 + k] = u[k] / l; } }
  geo.setAttribute('position', new T.BufferAttribute(q, 3)); geo.setAttribute('normal', new T.BufferAttribute(m, 3)); if (piel) geo.setAttribute('_reposo', a.position);   // como atributo: al vestir se copian los atributos y no lo demás
  return geo;
}
// tCara: R y G, hacia dónde mira la piel (en el marco de la cabeza); B, las cejas; A, dónde vale. tColor: el color, en proporción al de la piel; A, dónde vale
// dn: cuánto más arriba tiene la base de la nariz (ella)
export const caraFina = (s, tCara, tColor, tNariz, piel, dn = 0) => { const y = v => (v + dn).toFixed(4); Object.assign(s.uniforms, { tCara, tColor, tNariz, cPiel: { value: piel } });
  s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vCx,vCy;').replace('#include <defaultnormal_vertex>', '#include <defaultnormal_vertex>\nvCx=normalMatrix*(skinMatrix*vec4(1.,0.,0.,0.)).xyz;vCy=normalMatrix*(skinMatrix*vec4(0.,1.,0.,0.)).xyz;');
  const f = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vCx,vCy;uniform sampler2D tCara,tColor,tNariz;vec4 kNar=vec4(0.);uniform vec3 cPiel;vec4 kCara=vec4(0.);float kCol=0.;vec2 kBajo=vec2(0.);')
    .replace('#include <map_fragment>', `#include <map_fragment>\n{vec2 cu=vec2((vRep.x-(${X0}))/${X1 - X0},(${Y1}-vRep.y)/${(Y1 - Y0).toFixed(3)});vec4 kk=texture2D(tCara,cu),kc=texture2D(tColor,cu);if(vRep.z>-.03&&cu.y>0.&&cu.y<1.&&cu.x>0.&&cu.x<1.){kCara=kk;vec3 cz0=normalize(cross(vCx,vCy));float nz=dot(normalize(vNormal),cz0);
// la parte baja de la nariz, con la vista desde abajo: ahí la de frente no llega
kBajo=vec2(smoothstep(.0312,.0245,abs(vRep.x))*smoothstep(${y(.7660)},${y(.7705)},vRep.y)*smoothstep(${y(.796)},${y(.785)},vRep.y)*smoothstep(.068,.076,vRep.z),0.);if(kBajo.x>0.)kNar=texture2D(tNariz,vec2(vRep.x/.064+.5,(.692-dot(vRep.yz,vec2(.76604,.64279)))/.080));
kCol=kc.a*mix(smoothstep(.12,.42,nz),1.,kBajo.x);
vec3 pin=pow(kc.rgb*2.,vec3(2.2)),pn=pow(texture2D(tColor,vec2(cu.x,(.92-${y(.7795)})/.24)).rgb*2.,vec3(2.2))*mix(vec3(.50,.27,.21),vec3(1.),smoothstep(.25,.85,kNar.b));
diffuseColor.rgb=mix(diffuseColor.rgb,cPiel*mix(pin,pn,kNar.a*kBajo.x),kCol);}}`)
    .replace('vec3 m=texture2D(pMa,vMapUv).rgb;', 'vec3 m=mix(texture2D(pMa,vMapUv).rgb,vec3(1.,0.,0.),kCol);').replace('ce*smoothstep(.56,.28,lz)', 'ce*(1.-kCol)*smoothstep(.56,.28,lz)')
    .replace('#include <lights_lambert_fragment>', 'diffuseColor.rgb=mix(diffuseColor.rgb,pow(tCeja*.86,vec3(2.2)),kCara.b*kCol*.82);\n#include <lights_lambert_fragment>')
    .replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>\nif(kCara.a>.006){vec3 cx=normalize(vCx),cy=normalize(vCy),cz=normalize(cross(cx,cy));vec2 q=(kCara.rg*255.-127.5)/127.5;vec3 nc=normalize(cx*q.x+cy*q.y+cz*sqrt(max(0.,1.-dot(q,q))));float w=smoothstep(.05,.35,dot(nonPerturbedNormal,cz));vec3 nf=mix(nonPerturbedNormal,nc,w);if(kBajo.x>0.){vec2 r=(kNar.rg*255.-127.5)/127.5;vec3 cu=cy*.76604+cz*.64279,ce=-cy*.64279+cz*.76604;nf=mix(nf,normalize(cx*r.x+cu*r.y+ce*sqrt(max(0.,1.-dot(r,r)))),kBajo.x);}
// la piel deja pasar algo de luz: la sombra propia no cae de golpe
nf=normalize(nf+cz*(.05+.26*kBajo.x*kNar.a));{vec3 vv=normalize(vViewPosition);nf=normalize(nf+vv*max(0.,.25-dot(nf,vv)));}   // de canto, la piel reflejaba el cielo y salía gris
normal=normalize(mix(normal,nf,kCara.a));}`);
  s.fragmentShader = f; };
