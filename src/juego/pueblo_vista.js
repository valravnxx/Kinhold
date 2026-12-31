// Kinhold 2 — el pueblo dibujado: suelo, calles y dieciocho edificios con sus salas. Los materiales, el corte por salas y el hueco
// entre la cámara y el personaje salen de 03_Arte/Pueblo costero (web/mat.js); aquí los ilumina la misma luz que al resto del juego.
import * as THREE from 'three'; import { pinta, PU } from './pintura.js'; import { YM } from '../logica/puertos.js'; import { ligera, aligera } from './aligera.js';
const v4 = () => ({ value: new THREE.Vector4() }), lim = (x, a, b) => Math.min(b, Math.max(a, x)), ex = (k, dt) => 1 - Math.exp(-dt * k);
// Corte: se ve solo la sala en la que estás. uSa/uSb: la sala nueva y la de antes; uGa/uGb: grosor de sus muros; uYa/uYb: piso, altura de corte y altura del lado de la cámara
const nuevoCorte = () => ({ uDentro: { value: 0 }, uK: { value: 1 }, uInv: { value: new THREE.Matrix4() }, uCaja: v4(), uSa: v4(), uSb: v4(), uGa: v4(), uGb: v4(), uYa: v4(), uYb: v4(), uMira: { value: new THREE.Vector2(0, 1) }, uForz: v4(), uLibre: { value: new THREE.Vector4(99, 99, 99, 99) }, uPla: v4(), uPis: { value: new THREE.Vector2() }, uHu0: { value: null }, uHu1: { value: null } });
export const VISTA = { uOj: { value: new THREE.Vector3() }, uOjR: { value: 0 } };
const MARG = n => ['cal', 'piedra', 'mamposteria'].includes(n) ? .05 : n === 'barro' ? -.22 : -.03, f = v => { const s = String(v); return /[.e]/.test(s) ? s : s + '.'; };
const ZONAS = `
#ifndef ALTO4
#define ALTO4 1.06
#endif
#ifndef FRANJA
#define FRANJA .36
#endif
uniform float uDentro,uK;uniform mat4 uInv;uniform vec4 uCaja,uSa,uSb,uGa,uGb,uYa,uYb;uniform vec2 uMira;uniform vec4 uForz,uLibre;
// 0 dentro de la sala, 1 muro del fondo, 2 muro del lado de la cámara, 3 fuera, 4 y 5 franjas pegadas al muro del lado de la cámara, 6 balcón
int zona(vec2 q,vec4 s,vec4 g,float mar){vec4 h=g+mix(vec4(min(mar,.004)),vec4(mar),step(.4,g));if(q.x>uLibre.x&&q.y>uLibre.y&&q.x<uLibre.z&&q.y<uLibre.w)return 6;if(q.x<s.x-h.x||q.y<s.y-h.y||q.x>s.z+h.z||q.y>s.w+h.w)return 3;
 vec4 c=vec4(-uMira.x,-uMira.y,uMira.x,uMira.y)+uForz;vec4 d=vec4(q.x-s.x,q.y-s.y,s.z-q.x,s.w-q.y);bvec4 k=greaterThan(c,vec4(.24));bvec4 f=lessThan(d,vec4(.045));
 if(any(bvec4(f.x&&k.x,f.y&&k.y,f.z&&k.z,f.w&&k.w)))return 2;if(any(f))return 1;
 bvec4 a=lessThan(d,vec4(FRANJA)),b=lessThan(d,vec4(1.16));if(any(bvec4(a.x&&k.x,a.y&&k.y,a.z&&k.z,a.w&&k.w)))return 4;if(any(bvec4(b.x&&k.x,b.y&&k.y,b.z&&k.z,b.w&&k.w)))return 5;return 0;}
float tope(vec2 q,vec4 s,vec4 g,vec4 y,float mar){int z=zona(q,s,g,mar);
#ifdef FUERA
return 99.;
#endif
#ifndef CAMPANA
#ifndef HOJA
#ifndef TODO
if(z==5)z=0;
#endif
#endif
#endif
#ifdef ENTERO
if(z==4||z==5)z=0;if(z<2)return y.x+4.6;
#endif
#ifdef TODO
if(z<2||z==5)return y.x+6.;
#endif
#ifdef HOJA
if(z==2||z==4||z==5)return y.x+1.06;
#endif
return z<2?y.y:z==4?y.x+ALTO4:z==6?y.x+1.06:z==5?min(y.y,y.x+1.76):y.z;}
`;
// lo que brilla cada cosa: cuánto y cómo de cerrado
const BRI = { hierro: [.42, 26], cobre: [.8, 30], estano: [.7, 34], loza: [.55, 60], barro: [.06, 14], cal: [.02, 8], piedra: [.05, 14], tea: [.10, 22], tabla: [.08, 20], almagre: [.16, 30], azul: [.16, 30], verde: [.16, 30], hoja: [.14, 24], liso: [.10, 20] };
const LUZ = .95;   // las texturas del pueblo son de luz del día; las del resto del juego, más oscuras
const T = {};   // las texturas, compartidas entre los pueblos
// P: el puerto; sus casas salen de P.pueblo y sus archivos llevan `suf` (nada en Puerto Aldaba). perezoso: no se baja hasta que hace falta
export function crearPueblo({ gl, pide, grupo, P, suf = '', perezoso = false, tactil, fino = false, ligero = false, qc = { tri: 1, tex: 0, rel: 1, menudo: 0 }, cerca = 26, suelo, avisa = () => {} }) {
  const CASAS = P.pueblo.CASAS, blanco = new THREE.DataTexture(new Uint8Array([150, 140, 120, 255]), 1, 1), plano = new THREE.DataTexture(new Uint8Array([128, 128, 255, 255]), 1, 1); blanco.colorSpace = THREE.SRGBColorSpace; blanco.needsUpdate = plano.needsUpdate = true; const negro = new THREE.DataTexture(new Uint8Array([0, 0, 0, 255]), 1, 1); negro.needsUpdate = true;
  const lamina = async (b, tipo, color, rep = true) => { const t = new THREE.Texture(await createImageBitmap(new Blob([b], { type: tipo }), { imageOrientation: 'flipY', colorSpaceConversion: 'none', premultiplyAlpha: 'none', ...(qc.tex && rep ? { resizeWidth: qc.tex, resizeHeight: qc.tex, resizeQuality: 'medium' } : {}) })); t.flipY = false; if (rep) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = tactil ? 4 : 8; } if (color) t.colorSpace = THREE.SRGBColorSpace; t.needsUpdate = true; return t; };
  const deBase = s => { const a = atob(s.slice(s.indexOf(',') + 1)), u = new Uint8Array(a.length); for (let i = 0; i < u.length; i++) u[i] = a.charCodeAt(i); return u; };
  // cada textura se pide una vez; mientras llega, un color liso
  const tex = (n, pon, color) => { pon(color ? blanco : plano); (T[n] ??= pide('pueblo/t_' + n + '.webp').then(b => lamina(b, 'image/webp', color))).then(t => pon(t, true)).catch(() => { delete T[n]; }); };
  const materiales = C => { const M = {}; return (n, hoja = '') => { const k = n + hoja; if (M[k]) return M[k]; const m = new THREE.MeshLambertMaterial({ vertexColors: true, side: THREE.DoubleSide }); m.name = n; m.shadowSide = THREE.FrontSide; const lisa = n === 'vidrio' || n === 'llama';
    if (!lisa) { tex(n + '_c', (t, u) => { m.map = t; if (u) m.needsUpdate = true; }, true); if (n !== 'hoja' && qc.rel) { m.normalScale.set(1.1, 1.1); tex(n + '_n', (t, u) => { m.normalMap = t; if (u) m.needsUpdate = true; }); } } if (n === 'vidrio') { m.transparent = true; m.color.set('#bfd0c4'); }
    if (n === 'lana') m.defines = { ...m.defines, ALTO4: '.75' }; if (hoja) m.defines = { ...m.defines, [hoja]: 1, ...(hoja === 'ALTO' ? { FRANJA: '.46' } : hoja === 'VENT' ? { FRANJA: '.46', ALTO4: '.45' } : hoja === 'HONDO' || hoja === 'TODO' ? { FRANJA: '.80' } : {}) };
    const [bri, pul] = BRI[n] || [.03, 12];
    m.onBeforeCompile = s => { Object.assign(s.uniforms, C, VISTA); s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\ncentroid varying vec3 vPq;').replace('#include <project_vertex>', '#include <project_vertex>\nvec4 q9=vec4(transformed,1.);\n#ifdef USE_BATCHING\nq9=batchingMatrix*q9;\n#endif\nvPq=(modelMatrix*q9).xyz;');
      s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>
centroid varying vec3 vPq;${ZONAS}float rinc=1.,casa=0.,hond=0.;bool tajo=false;uniform vec3 uOj;uniform float uOjR;uniform sampler2D uHu0,uHu1;uniform vec4 uPla;uniform vec2 uPis;
float ru2(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);vec4 h=fract(sin(vec4(dot(i,vec2(12.9,78.2)),dot(i+vec2(1,0),vec2(12.9,78.2)),dot(i+vec2(0,1),vec2(12.9,78.2)),dot(i+1.,vec2(12.9,78.2))))*43758.5);return mix(mix(h.x,h.y,f.x),mix(h.z,h.w,f.x),f.y);}`)
        .replace('#include <clipping_planes_fragment>', `#include <clipping_planes_fragment>
if(uOjR>0.&&uDentro<.5&&vPq.y>uOj.y-.5){vec3 di=uOj-cameraPosition;float L=length(di);di/=L;float t=dot(vPq-cameraPosition,di);if(t<L-.7){float R=uOjR*(.30+.70*max(t,0.)/L)*clamp((L-t-.6)/2.4,0.,1.),a=1.-smoothstep(R*.70,R,length(vPq-cameraPosition-di*t));if(a>fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715)))))discard;}}
vec3 qC=(uInv*vec4(vPq,1.)).xyz;
if(uDentro>.001&&qC.x>uCaja.x&&qC.z>uCaja.y&&qC.x<uCaja.z&&qC.z<uCaja.w){
 float to=mix(tope(qC.xz,uSb,uGb,uYb,${f(MARG(n))}),tope(qC.xz,uSa,uGa,uYa,${f(MARG(n))}),uK);to=mix(uYa.w,to,uDentro);if(uK>.99&&zona(qC.xz,uSa,uGa,${f(MARG(n))})==3)to-=min(fwidth(qC.y),1.)*uDentro;if(qC.y>to)discard;tajo=true;int zz=zona(qC.xz,uSa,uGa,0.);if(zz!=3&&zz!=6&&zz!=2)casa=uDentro;if(qC.y<uYa.x-.3&&qC.z<-.42&&qC.z>uPla.y+.42&&qC.x>uPla.x+.42&&qC.x<uPla.x+uPla.z-.42)casa=hond=uDentro;}`)
        .replace('#include <color_fragment>', `rinc=clamp(vColor.a,0.,1.);{vec2 u=(qC.xz-uPla.xy)/max(uPla.zw,vec2(.01));if(qC.x>uPla.x+.4&&qC.x<uPla.x+uPla.z-.4&&qC.z>uPla.y+.4&&qC.z<uPla.y+uPla.w-.4){u.y=1.-u.y;float h0=qC.y-uPis.x,h1=qC.y-uPis.y;if(abs(h0)<.045)rinc*=texture2D(uHu0,u).r;else if(abs(h1)<.045)rinc*=texture2D(uHu1,u).r;}}diffuseColor.rgb*=clamp(vColor.rgb,0.,1.)*1.6;
 {float g=ru2(qC.xz*.9+qC.y*1.1)*.6+ru2(qC.zx*2.7+qC.y*3.1)*.4;diffuseColor.rgb*=mix(vec3(.84,.79,.72),vec3(1.),smoothstep(.05,.62,rinc+(g-.5)*.22));diffuseColor.rgb*=.93+.14*g;${n === 'cal' ? 'float b=smoothstep(1.1,.0,qC.y+(g-.5)*1.1);diffuseColor.rgb*=mix(vec3(1.),vec3(.80,.72,.60),b*.55);' : ''}}`); };
    return M[k] = pinta(m, { pue: k, medio: `alb*=${f(LUZ * (n === 'barro' ? 1.35 : 1))};ao=rinc*mix(1.,.86,casa)*mix(1.,.45,hond);sol*=mix(.45,1.,smoothstep(0.,.75,rinc))*mix(1.,.5,hond);alb*=mix(vec3(1.),vec3(1.05,.92,.78),casa)*mix(vec3(1.),vec3(.60,.42,.30),hond);bri=${f(bri)}*rinc;pul=${f(pul)};${n === 'hoja' || n === 'lona' ? 'tra=.30;' : ''}${n === 'vidrio' ? 'bri=.9;pul=120.;' : ''}`,
      tras: `${n === 'vidrio' ? 'gl_FragColor.a=.42;' : ''}${n === 'llama' ? 'gl_FragColor.rgb=vec3(5.2,2.5,.75)*vColor.rgb;' : ''}if(tajo&&!gl_FrontFacing)gl_FragColor=vec4(.020,.014,.011,1.);` }); }; };
  const POL = { r: { value: new THREE.Vector4(0, 0, 1, 1) }, t: { value: negro } };   // el polvo de cal y las rodadas (rojo y verde), si el pueblo los trae
  // ---- el suelo: el de la isla, y sobre él la tierra, la arena, la hierba y la roca del pueblo donde manda el pueblo
  { const m = new THREE.MeshLambertMaterial({ vertexColors: true }), U = { uPoR: POL.r, uPo: POL.t }; for (const n of ['tierra', 'arena', 'hierba', 'roca']) { U['c_' + n] = { value: blanco }; U['n_' + n] = { value: plano }; tex(n + '_c', t => { U['c_' + n].value = t; }, true); tex(n + '_n', t => { U['n_' + n].value = t; }); }
    m.onBeforeCompile = s => { Object.assign(s.uniforms, U); s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nattribute vec4 mez;varying vec4 vMz;varying vec3 vLp;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvMz=mez;vLp=position;'); s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>
varying vec4 vMz;varying vec3 vLp;uniform sampler2D uPo;uniform vec4 uPoR;uniform sampler2D c_tierra,c_arena,c_hierba,c_roca,n_tierra,n_arena,n_hierba,n_roca;`).replace('#include <map_pars_fragment>', `#include <map_pars_fragment>
vec3 dosT(sampler2D t,vec2 p,float e,float k){return mix(texture2D(t,p/e).rgb,texture2D(t,p.yx/(e*2.7)+.37).rgb,k);}`); };
    suelo.material = pinta(m, { terreno: 1, pue: 1, medio: `if(vMz.a>.004){vec2 p=vLp.xz;float f1=vn(p*1.7)*.6+vn(p*5.1)*.4,kk=smoothstep(.35,.65,vn(p*.21));vec3 w3=smoothstep(vec3(.18),vec3(.82),vMz.rgb+(f1-.5)*.55);
 vec3 cT=dosT(c_tierra,p,2.4,kk),cA=dosT(c_arena,p,2.6,kk),cH=dosT(c_hierba,p,2.2,kk),bn=pow(abs(n),vec3(3.));bn/=bn.x+bn.y+bn.z;vec3 cR=texture2D(c_roca,vLp.zy/2.6).rgb*bn.x+texture2D(c_roca,p/2.6).rgb*bn.y+texture2D(c_roca,vLp.xy/2.6).rgb*bn.z;
 vec3 k3=mix(mix(mix(cT,cH,w3.g),cA,w3.r),cR,w3.b),nT=mix(mix(mix(texture2D(n_tierra,p/2.4).rgb,texture2D(n_hierba,p/2.2).rgb,w3.g),texture2D(n_arena,p/2.6).rgb,w3.r),texture2D(n_roca,p/2.6).rgb,w3.b)*2.-1.;
 {vec2 up=(p-uPoR.xy)/uPoR.zw;if(up.x>0.&&up.y>0.&&up.x<1.&&up.y<1.){up.y=1.-up.y;vec2 po=texture2D(uPo,up).rg;k3=mix(k3,vec3(.74,.70,.61)*(.80+.36*f1),clamp(po.r*(.30+1.05*f1),0.,1.)*.74);k3*=1.-.30*po.g;}}
 float mo=smoothstep(.42+.12*f1,.08,vLp.y);k3*=mix(vec3(1.),vec3(.58,.54,.48),mo);k3*=.86+.26*vn(p*.13);k3=mix(k3,k3*vec3(.35,.62,.62),smoothstep(0.,-2.2,vLp.y));k3*=mix(vec3(1.),vec3(.74,.73,.66),w3.g)*mix(1.,.90,w3.r)*${f(LUZ)};
 float a=smoothstep(.15,.85,vMz.a+(f1-.5)*.35);
 // la lengua del agua: moja, se aclara y deja un cordón de espuma; así la arena no acaba en un filo
 float le=.055+.045*sin(uT*.45+vn(p/22.)*5.)+(vn(p*.7)-.5)*.10+(f1-.5)*.05;k3=mix(k3,vec3(.42,.47,.38),smoothstep(le+.03,le-.05,vLp.y)*.75);k3=mix(k3,vec3(.78),smoothstep(.022,.004,abs(vLp.y-le+(vn(p*3.1)-.5)*.02))*.55);
 alb=mix(alb,k3,a);ao=mix(ao,1.,a);n=normalize(n+vec3(nT.x,0.,-nT.y)*.7*a*(1.-smoothstep(30.,90.,D)));}` }); suelo.castShadow = false; }
  // ---- los edificios
  let DV = null, sala = null, dentro = null, todo = false; const EDI = [], LUCES = [], botes = [], cola = [], g0 = new THREE.Group(); g0.position.y = YM; grupo.add(g0); g0.updateMatrixWorld(true);
  const abre = async b => (await gl.parseAsync(b, '')).scene, DEF = n => n === 'afuera' ? 'FUERA' : n === 'campana' || n.endsWith('_campana') ? 'CAMPANA' : n === 'escalera' ? 'ENTERO' : n === 'ventanas' ? 'VENT' : n.endsWith('_alto') ? 'ALTO' : n.endsWith('_hondo') ? 'HONDO' : n.endsWith('_todo') ? 'TODO' : '', oscuro = new THREE.MeshBasicMaterial({ color: new THREE.Color(.020, .014, .011) });
  class Edificio {
    constructor(c) { const L = DV.casas[c.c]; Object.assign(this, { c, L, G: {}, puertas: L.puertas.map(p => ({ p, a: 0, n: [] })), velos: [], sala: null, previa: null, k: 1, den: 0, est: 0, d: 99 }); this.o = new THREE.Group(); this.o.position.set(c.x, c.y, c.z); this.o.rotation.y = c.ry; g0.add(this.o); this.o.updateMatrixWorld(true); const C = this.C = nuevoCorte(); C.uInv.value.copy(this.o.matrixWorld).invert(); C.uLibre.value.set(...(L.libre || [99, 99, 99, 99])); C.uPla.value.set(...L.planta); C.uPis.value.set(...L.pisos); C.uCaja.value.set(...L.caja); for (const i of [0, 1]) { C['uHu' + i].value = blanco1; if (L.huellas[i]) lamina(deBase(L.huellas[i]), 'image/png', false, false).then(t => { C['uHu' + i].value = t; }); }
      this.mat = materiales(C); [this.PW, this.PF] = [L.planta[2], L.planta[3]]; for (const l of L.luces) { if (c.c === 'h_hornos' && l[3] > 3) continue;   // ahí, las llamas van una a una; alumbran solo las dos luces de cada horno
        const s = this.en(l[0], l[1] - .3, l[2]); LUCES.push({ p: [c.x + l[0] * c.co + l[2] * c.si, l[1] + c.y + YM, c.z - l[0] * c.si + l[2] * c.co], f: l[3] * (c.c === 'h_hornos' ? .3 : 1), s, E: this }); } this.mete(L.salas[0], 'uSa', 'uGa', 'uYa'); this.mete(L.salas[0], 'uSb', 'uGb', 'uYb'); }
    loc(x, z) { const c = this.c; x -= c.x; z -= c.z; return [x * c.co - z * c.si, x * c.si + z * c.co]; }
    en(x, y, z) { return this.L.salas.find(s => { const q = s.r; return y > s.y - .6 && y < s.y + 3 && x > q[0] - .02 && z > q[1] - .02 && x < q[2] + .02 && z < q[3] + .02; }) || null; }
    donde(x, y, z) { const L = this.L; for (const s of L.salas) { const q = s.r, g = s.g; if (y > (s.y ? 2.33 : -.6) && y < s.y + (s.y ? 3 : 2.35) && x > q[0] - g[0] * .5 && z > q[1] - g[1] * .5 && x < q[2] + g[2] * .5 && z < q[3] + g[3] * .5) return s; } if (L.balcon && y > 2.5 && z > -.6 && z < 1.6 && Math.abs(x) < this.PW) return L.salas.find(s => s.n === L.balcon); return null; }
    mete(s, a, g, y) { const C = this.C; if (this.L.balcon && a === 'uSa') C.uLibre.value.set(...(s.y > 1 ? this.L.libre : [99, 99, 99, 99])); C[a].value.set(...s.r); C[g].value.set(...s.g); C[y].value.set(s.y, s.y + s.a, s.y + .45, this.L.alto); }
    cambia(s) { if (s === this.sala) return; if (s) { if (this.sala) { this.mete(this.sala, 'uSb', 'uGb', 'uYb'); this.k = 0; } else { this.mete(s, 'uSb', 'uGb', 'uYb'); this.k = 1; } this.mete(s, 'uSa', 'uGa', 'uYa'); this.previa = this.sala; } this.sala = s; }
    async carga(lejos) { const n = 'pueblo/' + this.c.c, E = await abre(await (lejos ? pide(n + (ligero ? '_x.glb' : '_l.glb')) : fino ? pide(n + '.glb').catch(() => pide(n + '_m.glb')) : pide(n + '_m.glb'))), L = this.L; if (!lejos) aligera(E, Math.min(1, qc.tri * 1.4), .02);   // la de lejos ya viene ligera: recortada otra vez, se rompe
 const hojas = new Set(L.puertas.map(p => p.g)), nd = q => E.getObjectByName(q); E.traverse(o => { if (!o.isMesh) return; let h = ''; for (let q = o; q; q = q.parent) h = hojas.has(q.name) ? 'HOJA' : DEF(q.name) || h; o.material = this.mat(o.material.name, h); o.receiveShadow = true; });
      if (lejos) { this.lejos = E; E.traverse(o => { if (o.isMesh) o.castShadow = !/vidrio|llama|barro|hierro/.test(o.material.name); }); this.o.add(E); this.est = Math.max(this.est, 1); return; }
      for (const s of L.salas) { this.G[s.n] = nd(s.n); for (const w of ['_alto', '_hondo', '_todo', '_campana']) { const q = nd(s.n + w) || (w === '_campana' && s.n === 'cocina' && nd('campana')); if (q && this.G[s.n]) this.G[s.n].add(q); } }
      for (const q of ['obra', 'ventanas', 'escalera', 'tejado', 'afuera', ...hojas]) nd(q)?.traverse(o => { if (o.isMesh) o.castShadow = !/vidrio|llama/.test(o.material.name); });
      for (const q of this.puertas) { q.n = [nd(q.p.g)]; } this.cerca = E; E.visible = false; this.o.add(E); this.tapado(); this.est = 2; }
    // las tapas: para que lo cortado se vea macizo y lo de fuera de la sala, a oscuras
    tapado() { const C = this.C, L = this.L, { PW, PF } = this, vs = 'centroid varying vec3 w;void main(){vec4 q=modelMatrix*vec4(position,1.);w=q.xyz;gl_Position=projectionMatrix*viewMatrix*q;}', add = (g, m, x, y, z) => { const o = new THREE.Mesh(g, m); o.position.set(x, y, z); this.cerca.add(o); return o; }, pla = (a, b) => (L.redonda ? new THREE.CircleGeometry(L.redonda, 48) : new THREE.PlaneGeometry(a, b)).rotateX(-Math.PI / 2), NE = 'vec4(.020,.014,.011,';
      const os = l => new THREE.ShaderMaterial({ uniforms: C, transparent: !l, side: THREE.DoubleSide, vertexShader: vs, fragmentShader: 'centroid varying vec3 w;' + ZONAS + `void main(){vec3 q=(uInv*vec4(w,1.)).xyz;${l ? `if(q.y>mix(tope(q.xz,uSb,uGb,uYb,.05),tope(q.xz,uSa,uGa,uYa,.05),uK))discard;gl_FragColor=${NE}1.);` : `float a=mix(zona(q.xz,uSb,uGb-.04,0.)==3?1.:0.,zona(q.xz,uSa,uGa-.04,0.)==3?1.:0.,uK)*uDentro;if(a<.01)discard;gl_FragColor=${NE}a);`}}` });
      add(pla(PW - .06, PF - .06), oscuro, 0, -.007, -PF / 2); const V = [...(L.huecos || [])]; for (const p of L.puertas) { const c = Math.abs(Math.cos(p.ry)) > .7, q = [p.c[0], p.c[2], c ? p.w / 2 : .4, c ? .4 : p.w / 2]; if (!V.some(v => v + '' === q + '')) V.push(q); } const N = V.length;
      this.tapas = [1, 2].map(z => add(pla(PW - .04, PF - .04), new THREE.ShaderMaterial({ uniforms: { ...C, uP: { value: V.map(q => new THREE.Vector4(...q)) } }, vertexShader: vs, fragmentShader: 'centroid varying vec3 w;' + ZONAS + `uniform vec4 uP[${N}];void main(){if(uDentro<.9)discard;vec2 q=(uInv*vec4(w,1.)).xz;vec4 s=uK>.5?uSa:uSb,g=uK>.5?uGa:uGb;if(q.x>s.x&&q.y>s.y&&q.x<s.z&&q.y<s.w)discard;if(zona(q,s,g,0.)!=${z})discard;${z === 2 ? `for(int i=0;i<${N};i++){vec2 d=abs(q-uP[i].xy)-uP[i].zw;if(max(d.x,d.y)<0.)discard;}` : ''}gl_FragColor=${NE}1.);}` }), 0, 0, -PF / 2));
      this.esq = esquinas(); this.cerca.add(this.esq); this.tapa = add(pla(PW - .08, PF - .08), os(0), 0, 1.05, -PF / 2); const mv = os(1); for (const p of L.puertas.filter((p, i, t) => !p.entre.includes('fuera') && t.findIndex(q => q.c + '' === p.c + '') === i)) { const w = add(new THREE.PlaneGeometry(p.w + .06, p.h + .04), mv, 0, 0, 0); Object.assign(w, { e: p.entre, c: p.c, h: p.h, ry_: p.ry }); w.rotation.y = p.ry; w.visible = false; this.velos.push(w); } }
    // J: tú, en medidas del pueblo; o null si no estás. gente: los demás del puerto
    paso(dt, J, ojo, gente, giroCam) { const c = this.c, C = this.C, L = this.L, dO = Math.hypot(ojo.x - c.cx, ojo.z - c.cz) - c.r, dJ = J ? Math.hypot(J.x - c.cx, J.z - c.cz) - c.r : 1e9, d = this.d = J ? dJ : dO, [lx, lz] = J ? this.loc(J.x, J.z) : [0, 99], ly = J ? J.y - c.y : 0; this.cambia(d < 4 && this.est === 2 ? this.donde(lx, ly, lz) : null); const cer = this.est === 2 && d < cerca; if (this.lejos) this.lejos.visible = !cer; if (this.vl !== cer) { this.vl = cer; for (const [m, i] of this.ids || []) m.setVisibleAt(i, !cer); } if (this.cerca) this.cerca.visible = cer;
      this.den += ((this.sala ? 1 : 0) - this.den) * ex(7, dt); if (!this.sala && this.den < .004) this.den = 0; if (this.sala && this.den > .997) this.den = 1; C.uDentro.value = this.den; if (this.den > 0) { PU.uCasaD.value = this.den; PU.uCasaI.value.copy(C.uInv.value); PU.uCasaC.value.copy(C.uCaja.value); } if (!cer) return;
      for (const q of this.puertas) { const p = q.p; let o = Math.abs(p.c[1] - ly) < 1 && Math.hypot(p.c[0] - lx, p.c[2] - lz) < 1.45; if (!o) for (const g of gente) { const [a, b] = this.loc(g.x, g.z); if (Math.abs(g.y - c.y - p.c[1]) < 1 && Math.hypot(p.c[0] - a, p.c[2] - b) < 1.3) { o = true; break; } } q.a += ((o ? p.s * 1.62 : 0) - q.a) * ex(o ? 5.5 : 3, dt); for (const n of q.n) if (n) n.rotation.y = q.a; }
      this.k = Math.min(1, this.k + dt * 4); C.uK.value = this.k * this.k * (3 - 2 * this.k); const den = this.den, y = (this.k > .5 ? C.uYa : C.uYb).value; this.tapas[0].position.y = y.y + .003; this.tapas[1].position.y = y.z + .003; this.tapas[0].visible = this.tapas[1].visible = den > .9; this.tapa.visible = den > 0; this.esq.pon(C, den > .9); this.tapa.position.y = (this.sala || { y: C.uYa.value.x }).y + .456; C.uMira.value.set(Math.sin(giroCam - c.ry), Math.cos(giroCam - c.ry)); C.uForz.value.w += ((this.sala && lz > -.35 && ly > 2 ? 2 : 0) - C.uForz.value.w) * ex(30, dt);
      for (const s of L.salas) if (this.G[s.n]) this.G[s.n].visible = this.sala ? s === this.sala || (s === this.previa && this.k < 1) || den < 1 : d < (tactil ? 4 : 7);
      for (const w of this.velos) { w.visible = den > .5 && w.e.includes(this.sala?.n); if (w.visible) { const s = this.sala.r, ax = (s[0] + s[2]) / 2 - w.c[0], az = (s[1] + s[3]) / 2 - w.c[2], nx = Math.sin(w.ry_), nz = Math.cos(w.ry_), g = Math.sign(ax * nx + az * nz); w.position.set(w.c[0] - nx * g * .125, w.c[1] + w.h / 2, w.c[2] - nz * g * .125); } } }
  }
  const blanco1 = new THREE.DataTexture(new Uint8Array([255, 255, 255, 255]), 1, 1); blanco1.needsUpdate = true;
  let pedido = null; const arranca = () => pedido ??= (async () => { DV = JSON.parse(new TextDecoder().decode(await pide(`pueblo_casas${suf}.json`))); if (DV.polvo) { const [a, b, c, d, i] = DV.polvo; lamina(deBase(i), 'image/webp', false, false).then(t => { POL.r.value.set(a, b, c, d); POL.t.value = t; }).catch(() => {}); } for (const l of DV.luces) LUCES.push({ p: [l[0], l[1] + YM, l[2]], f: l[3], s: null, E: null }); for (const c of CASAS) EDI.push(new Edificio(c));
    const cc = nuevoCorte(); cc.uInv.value.copy(g0.matrixWorld).invert(); const mc = materiales(cc), sueltos = [], calle = async n => { const E = await abre(await pide(n)); aligera(E, qc.tri, .05); E.traverse(o => { if (!o.isMesh) return; o.material = mc(o.material.name); o.receiveShadow = true; let g = o; while (g && !/^(pavimento|muelle|enseres|muros|plantas|penas|bote_)/.test(g.name)) g = g.parent; o.castShadow = !/^pavimento/.test(g?.name || '') && !(ligero ? /vidrio|llama|esparto|hierro|lana|liso|loza/ : /vidrio|llama/).test(o.material.name); }); g0.add(E); E.updateMatrixWorld(true); sueltos.push(E); for (const k in DV.botes) { const o = E.getObjectByName(k); if (o) { const c = new THREE.Box3().setFromObject(o).getCenter(new THREE.Vector3()); g0.worldToLocal(c); const w = new THREE.Group(); w.position.set(c.x, DV.botes[k][1], c.z); g0.add(w); w.updateMatrixWorld(true); w.attach(o); botes.push({ o: w, y: w.position.y, f: botes.length * 1.7 }); } } };
    await calle(`pueblo_calle${suf}${ligero ? '_m' : ''}.glb`); const lejos = [...EDI].sort((a, b) => Math.hypot(a.c.cx, a.c.cz) - Math.hypot(b.c.cx, b.c.cz)); const tanda = async () => { while (lejos.length) await lejos.shift().carga(true); }; await Promise.all([tanda(), tanda(), calle(`pueblo_plantas${suf}${ligero ? '_m' : ''}.glb`)]); junta(mc, sueltos); todo = true; })().catch(e => { avisa('El pueblo no se ha podido cargar entero: ' + e.message); if (!DV) setTimeout(() => { pedido = null; }, 8000); }); if (!perezoso) arranca();
  // cuando está todo, lo que no se mueve se junta por materiales: treinta órdenes de dibujo en vez de quinientas, y cada trozo se sigue apagando solo si no se ve
  function junta(mc, sueltos) {
    const K = new Map(), inv = g0.matrixWorld.clone().invert(), M = new THREE.Matrix4(), N = new THREE.Matrix3(), v = new THREE.Vector3(), mete = (raiz, E) => { raiz.updateMatrixWorld(true); raiz.traverse(o => { if (!o.isMesh) return; const k = o.material.name + (o.castShadow ? '+' : '-'); (K.get(k) || K.set(k, []).get(k)).push([o, E]); }); };
    for (const s of sueltos) mete(s, null); for (const E of EDI) if (E.lejos) { mete(E.lejos, E); E.ids = []; }
    for (const [k, L] of K) { let nv = 0, ni = 0; for (const [o] of L) { nv += o.geometry.attributes.position.count; ni += o.geometry.index.count; } const n = k.slice(0, -1), m = new THREE.BatchedMesh(L.length, nv, ni, mc(n)); m.castShadow = k.endsWith('+'); if (qc.menudo && !/^(cal|piedra|mamposteria|teja|barro|tabla|tea|tierra|hoja|almagre|azul|verde|masa|losa|empedrado|canto)/.test(n)) MENUDO.push(m); m.receiveShadow = true; m.sortObjects = false; m.frustumCulled = false;
      for (const [o, E] of L) { const a = o.geometry.attributes, c = a.position.count, P = new Float32Array(c * 3), Q = new Int8Array(c * 3), U = new Float32Array(c * 2), C = new Uint8Array(c * 4); M.multiplyMatrices(inv, o.matrixWorld); N.getNormalMatrix(M); for (let i = 0; i < c; i++) { v.fromBufferAttribute(a.position, i).applyMatrix4(M); P[i * 3] = v.x; P[i * 3 + 1] = v.y; P[i * 3 + 2] = v.z; v.fromBufferAttribute(a.normal, i).applyMatrix3(N).normalize(); Q[i * 3] = v.x * 127; Q[i * 3 + 1] = v.y * 127; Q[i * 3 + 2] = v.z * 127; if (a.uv) { U[i * 2] = a.uv.getX(i); U[i * 2 + 1] = a.uv.getY(i); } for (let q = 0; q < 4; q++) C[i * 4 + q] = a.color.itemSize > q ? Math.round(a.color.getComponent(i, q) * 255) : 255; }
        const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(P, 3)); g.setAttribute('normal', new THREE.BufferAttribute(Q, 3, true)); g.setAttribute('uv', new THREE.BufferAttribute(U, 2)); g.setAttribute('color', new THREE.BufferAttribute(C, 4, true)); g.setIndex(new THREE.BufferAttribute(new Uint32Array(o.geometry.index.array), 1)); const id = m.addInstance(m.addGeometry(g)); m.setMatrixAt(id, M.identity()); if (E) { E.ids.push([m, id]); m.setVisibleAt(id, !E.vl); } o.geometry.dispose(); }
      g0.add(m); m.updateMatrixWorld(true); }
    for (const s of sueltos) s.removeFromParent(); for (const E of EDI) if (E.lejos) { E.lejos.removeFromParent(); E.lejos = null; }
  }
  const MENUDO = []; if (qc.menudo) grupo.userData.medio = D => { const v = D < qc.menudo * 2.2 + 40; for (const m of MENUDO) m.visible = v; };
  let ocupado = false; const J0 = { x: 0, z: 0, y: 0 }, ojo = new THREE.Vector3(), hech = new THREE.Vector3();
  return { P, get listo() { return arranca(); }, EDI, LUCES, get todo() { return todo; }, get humos() { return todo && DV.humos; }, get dentro() { return dentro; }, get den() { return dentro ? dentro.den : 0; }, // la casa, sin su número, y la sala si se llama de otra manera
    nombre(di) { if (!dentro) return ''; const c = dentro.L.nombre.replace(/ [A-F1-9]$/, ''), l = dentro.L.nombres[dentro.sala.n]; return di(c) + (dentro.L.salas.length > 1 && l !== c ? ', ' + di(l.toLowerCase()) : ''); },
    // tu: {x, y, z} en medidas del puerto, o null si no estás en tierra aquí
    paso(dt, tu, cam, giroCam, gente, h) { if (!grupo.visible) { dentro = null; return; } arranca(); g0.worldToLocal(ojo.setFromMatrixPosition(cam.matrixWorld)); const J = tu ? Object.assign(J0, { x: tu.x, y: tu.y - YM, z: tu.z }) : null; dentro = null; for (const E of EDI) { E.paso(dt, J, ojo, gente, giroCam); if (E.sala) dentro = E; } for (const b of botes) { const t = h * .9 + b.f; b.o.position.y = b.y + .045 * Math.sin(t) + .02 * Math.sin(t * 1.7); b.o.rotation.set(.022 * Math.sin(t * .83), 0, .045 * Math.sin(t * 1.13 + 1)); }
      if (tu) { VISTA.uOj.value.copy(grupo.localToWorld(hech.set(tu.x, tu.y + 1.15, tu.z))); VISTA.uOjR.value = 1.75; }
      if (!ocupado && todo && tu) { const q = EDI.filter(E => E.est === 1 && E.d < cerca + 4).sort((a, b) => a.d - b.d)[0]; if (q) { ocupado = true; q.carga().catch(() => { q.est = 1; }).finally(() => { ocupado = false; }); } } },
    // las seis luces que más cuentan alrededor de un punto: dentro, las de tu sala; fuera, los faroles
    luces(p, noche, h) { const de = dentro && dentro.den > .3 ? dentro : null; return LUCES.filter(l => Math.abs(l.p[0] - p.x) < 22 && Math.abs(l.p[2] - p.z) < 22 && (de ? l.E === de && l.s === de.sala : !l.s)).map(l => [Math.hypot(l.p[0] - p.x, (l.p[1] - p.y - 1) * 1.5, l.p[2] - p.z), l]).sort((a, b) => a[0] - b[0]).slice(0, 6).map(([, l], i) => [...l.p, l.f * (1 + .09 * Math.sin(h * 11 + i * 7) + .06 * Math.sin(h * 23.7 + i * 3)) * (de ? .62 + noche * .14 : noche)]); } };
}
// tapas verticales donde el muro cortado se junta con el que sigue entero
function esquinas() { const g = new THREE.BufferGeometry(), P = new Float32Array(8 * 6 * 3); g.setAttribute('position', new THREE.BufferAttribute(P, 3)); const o = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ color: new THREE.Color(.020, .014, .011), side: THREE.DoubleSide })); o.frustumCulled = false;
  o.pon = (C, visto) => { o.visible = visto; if (!visto) return; const b = C.uK.value > .5, s = (b ? C.uSa : C.uSb).value, G = (b ? C.uGa : C.uGb).value, y = (b ? C.uYa : C.uYb).value, m = C.uMira.value, F = C.uForz.value, k = [-m.x + F.x > .24, -m.y + F.y > .24, m.x + F.z > .24, m.y + F.w > .24]; let n = 0; const e = .045, p = .045, q = (ax, az, bx, bz) => { const y0 = y.z, y1 = y.y - .002; P.set([ax, y0, az, bx, y0, bz, bx, y1, bz, ax, y0, az, bx, y1, bz, ax, y1, az], n); n += 18; };
    for (const [i, z] of [[1, s.y + e], [3, s.w - e]]) if (k[i]) { if (!k[0]) q(s.x - G.x - (G.x > .4 ? p : 0), z, s.x, z); if (!k[2]) q(s.z, z, s.z + G.z + (G.z > .4 ? p : 0), z); }
    for (const [i, x] of [[0, s.x + e], [2, s.z - e]]) if (k[i]) { if (!k[1]) q(x, s.y - G.y - (G.y > .4 ? p : 0), x, s.y); if (!k[3]) q(x, s.w, x, s.w + G.w + (G.w > .4 ? p : 0)); }
    g.setDrawRange(0, n / 3); g.attributes.position.needsUpdate = true; }; return o; }
void PU;
