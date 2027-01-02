// Kinhold 2 — el mar dibujado: una rejilla que se hace más gruesa con la distancia, movida por las olas de src/logica/mar.js.
import * as THREE from 'three'; import { N } from '../logica/mar.js'; import { PU, GLSL, MODO } from './pintura.js'; import { MUNDO } from '../logica/costa.js'; import { ABRIGO } from '../logica/puertos.js'; import { VISTA } from './vista_barcos.js'; import { CASCO_BOTE } from './bote_vista.js';
import { techo, techoY } from './barco_vista.js';
const MAXB = 4;
function rejilla(M, niveles, s0) {
  const pos = [], idx = []; let s = s0;
  for (let l = 0; l < niveles; l++, s *= 2) { const id = new Map(), h = M / 2, hueco = l ? M / 4 - 1 : 0, v = (i, j) => { const k = i * 4096 + j; let q = id.get(k); if (q === undefined) { q = pos.length / 3; pos.push(i * s, s, j * s); id.set(k, q); } return q; };
    for (let j = -h; j < h; j++) for (let i = -h; i < h; i++) { if (l && i >= -hueco && i < hueco && j >= -hueco && j < hueco) continue; const a = v(i, j), b = v(i + 1, j), c = v(i + 1, j + 1), d = v(i, j + 1); if ((i + j) & 1) idx.push(a, d, b, b, d, c); else idx.push(a, d, c, a, c, b); } }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(pos), 3)); g.setAttribute('normal', new THREE.BufferAttribute(new Float32Array(pos.length).map((_, i) => i % 3 === 1 ? 1 : 0), 3)); g.setIndex(new THREE.BufferAttribute(new Uint32Array(idx), 1)); g.boundingSphere = new THREE.Sphere(new THREE.Vector3(), 1e7); return g;
}
export function crearMarVista(r, escena, mar, { malla = 96, costa } = {}) {
  const flota = r.extensions.has('OES_texture_float_linear'), T = flota ? THREE.FloatType : THREE.HalfFloatType, Arr = flota ? Float32Array : Uint16Array, H = THREE.DataUtils.toHalfFloat;
  const tx = () => { const t = new THREE.DataTexture(new Arr(N * N * 4), N, N, THREE.RGBAFormat, T); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.minFilter = t.magFilter = THREE.LinearFilter; return t; };
  const D = mar.c.map(tx), S = mar.c.map(tx), CAS = [...Object.values(VISTA).map(v => v.casco), CASCO_BOTE], NZ = 112, NY = CAS.reduce((s, c) => s + c.ny, 0), mg = new Uint16Array(NZ * NY); { let o = 0; for (const c of CAS) { c.fila = o; c.manga.forEach((f, j) => { const fi = new Float32Array(NZ); for (let i = 0; i < NZ; i++) { const u = i / (NZ - 1) * (c.nz - 1), k = Math.min(c.nz - 2, Math.floor(u)); fi[i] = f[k] + (f[k + 1] - f[k]) * (u - k); if (c.fino && fi[i] > .03) fi[i] += c.fino; } const pz = (c.z1 - c.z0) / (NZ - 1); const hay = [...fi.keys()].filter(i => fi[i] > .03), a = hay[0], b = hay.at(-1); for (let i = 0; i < NZ; i++) mg[(o + j) * NZ + i] = H(!hay.length ? -9 : i === a - 1 || i === b + 1 ? .16 : i < a ? -(a - 1 - i) * pz : i > b ? -(i - b - 1) * pz : fi[i]); }); o += c.ny; } } // las mangas de todos los cascos, uno encima de otro; más allá de la roda y del codaste, el grueso de la roda y del codaste y luego, en negativo, lo que falta hasta el casco: ni se ve agua por dentro ni la espuma acaba en un corte
  const tm = new THREE.DataTexture(mg, NZ, NY, THREE.RedFormat, THREE.HalfFloatType); tm.minFilter = tm.magFilter = THREE.LinearFilter; tm.needsUpdate = true;
  // la estela: un cuadro de 200 m alrededor del barco donde la espuma se queda y se borra despacio
  const ES = 200, EP = 512, eo = { minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter, depthBuffer: false }; let ea = new THREE.WebGLRenderTarget(EP, EP, eo), eb = new THREE.WebGLRenderTarget(EP, EP, eo); const ec = new THREE.Vector2(1e9, 0);
  const U = { uD: { value: D }, uS: { value: S }, uL: { value: mar.c.map(c => c.L) }, uC: { value: new THREE.Vector3() }, uHs: { value: 1 }, uM: { value: malla / 2 }, tM: { value: tm }, nB: { value: 0 }, iB: { value: Array.from({ length: MAXB }, () => new THREE.Matrix4()) }, uBa: { value: Array.from({ length: MAXB }, () => new THREE.Vector4()) }, uFi: { value: Array.from({ length: MAXB }, () => new THREE.Vector2()) }, uTecho: techo, uTechoY: techoY, /* donde se corta la borda para verte abajo, el agua llega hasta el corte */ tE: { value: ea.texture }, uE: { value: new THREE.Vector3(0, 0, ES) }, tC: { value: costa }, uCo: { value: new THREE.Vector4(MUNDO.x0, MUNDO.z0, 1 / MUNDO.ancho, 1 / MUNDO.alto) }, uAb: { value: ABRIGO.map(a => new THREE.Vector4(a.x, a.z, a.r0, a.r1)) } };
  const mat = new THREE.MeshLambertMaterial({ color: '#fff' }); mat.onBeforeCompile = s => { Object.assign(s.uniforms, U, PU);
    s.vertexShader = s.vertexShader.replace('#include <common>', `#include <common>
uniform sampler2D uD[3];uniform float uL[3];uniform vec3 uC;uniform float uM;uniform vec4 uAb[${ABRIGO.length}];uniform sampler2D tC;uniform vec4 uCo;uniform float uT,uDir;varying vec2 vQ;varying vec3 vW;varying float vAb;varying vec3 vRo;uniform float uHs;uniform vec2 uOr;varying vec2 vOl;varying vec3 vRe;`).replace('#include <begin_vertex>', `float es=position.y;vec2 w=position.xz+floor(uC.xz/(2.*es))*2.*es;vec2 dd=abs(w-uC.xz)/(uM*es);float al=smoothstep(.70,.95,max(dd.x,dd.y));w-=fract(w/(2.*es))*2.*es*al;
float dq=distance(w,uC.xz);vec3 dp=textureLod(uD[0],w/uL[0]+.5/64.,0.).xyz*(1.-smoothstep(350.,1100.,dq))+textureLod(uD[1],w/uL[1]+.5/64.,0.).xyz*(1.-smoothstep(70.,200.,dq))+textureLod(uD[2],w/uL[2]+.5/64.,0.).xyz*(1.-smoothstep(12.,34.,dq));
float ab_=1.;for(int i=0;i<${ABRIGO.length};i++)ab_=min(ab_,mix(.13,1.,smoothstep(uAb[i].z,uAb[i].w,distance(w,uAb[i].xy))));// la costa: el mar de fondo se apaga según baja el fondo, y en su lugar entran olas que avanzan hacia la playa
vec2 cq=(w-uCo.xy)*uCo.zw;vec3 ce=vec3(60.*uCo.zw,0.);float ct=textureLod(tC,cq,0.).r*510.-60.;float fo=smoothstep(8.,170.,ct);dp*=mix(.16,1.,fo)*ab_;vAb=ab_;
float ro=0.;if(ct<105.&&ct>-30.){vec2 gr=vec2(textureLod(tC,cq+ce.xz,0.).r-textureLod(tC,cq-ce.xz,0.).r,textureLod(tC,cq+ce.zy,0.).r-textureLod(tC,cq-ce.zy,0.).r);float ex=.30+.70*smoothstep(-.5,.8,dot(normalize(gr+1e-5),-vec2(sin(uDir),cos(uDir))));float ph=ct/27.+uT/6.2+.35*sin(w.x*.021+w.y*.013)+.2*sin(w.x*.05-w.y*.043),s=.5+.5*sin(ph*6.2832);ro=pow(s,3.5)*smoothstep(105.,45.,ct)*smoothstep(-22.,14.,ct)*ex*ab_;dp.y+=ro*(.42+uHs*.38);}vRo=vec3(ro,ct,0.);
vec3 transformed=vec3(w.x+dp.x,dp.y,w.y+dp.z);vQ=w;vW=transformed;vOl=(w-uOr)+dp.xz;`).replace('#include <project_vertex>', 'vRe=vec3(w.x-cameraPosition.x+dp.x,transformed.y-cameraPosition.y,w.y-cameraPosition.z+dp.z);vec4 mvPosition=vec4(mat3(viewMatrix)*vRe,1.);gl_Position=projectionMatrix*mvPosition;');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>
uniform sampler2D uD[3],uS[3],tM,tE;uniform float uL[3],uHs;uniform vec3 uC,uE;uniform int nB;uniform mat4 iB[${MAXB}];uniform vec4 uBa[${MAXB}];uniform vec2 uFi[${MAXB}];uniform float uTecho,uTechoY;varying vec2 vQ;varying vec3 vW;varying float vAb;varying vec3 vRo;varying vec2 vOl;varying vec3 vRe;uniform sampler2D tC;uniform vec4 uCo;uniform vec3 cHondo,cMedio,cClaro;
${GLSL}`).replace('#include <color_fragment>', `
float casco=9.;for(int i=0;i<${MAXB};i++){if(i>=nB)break;vec3 l=(iB[i]*vec4(vW,1.)).xyz;if(uTecho>0.&&vViewPosition.z<uTecho+1.2)l.y=min(l.y,uTechoY);vec2 q=vec2((l.z-uBa[i].x)*uBa[i].y,(l.y-uBa[i].z)*uBa[i].w);float fu=max(-q.x,q.x-1.)/uBa[i].y;if(fu<2.&&q.y<1.&&q.x*q.x>=0.){float mg=texture2D(tM,vec2((clamp(q.x,0.,1.)*${NZ - 1}.+.5)/${NZ}.,(uFi[i].x+clamp(q.y*(uFi[i].y-1.)+.5,.5,uFi[i].y-.5))/${NY.toFixed(1)})).r;if(abs(l.x)<mg-.05)discard;casco=min(casco,abs(l.x)-mg+max(fu,0.));}}
float dq=distance(vQ,uC.xz);vec3 f=vec3(1.-smoothstep(1800.,5000.,dq),1.-smoothstep(220.,900.,dq),1.-smoothstep(40.,150.,dq));
vec4 s0=texture2D(uS[0],vQ/uL[0]+.5/64.),s1=texture2D(uS[1],vQ/uL[1]+.5/64.),s2=texture2D(uS[2],vQ/uL[2]+.5/64.);
vec2 pe=s0.xy*f.x+s1.xy*f.y+s2.xy*f.z;float alt=s0.w*f.x+s1.w*f.y+s2.w*f.z;
float esp=(s0.z+s1.z*mix(1.,f.y,.6)+s2.z*mix(1.,f.z,.6));esp=smoothstep(.29,.88,esp)*smoothstep(.3,.9,vAb);{float fo=mix(.16,1.,smoothstep(8.,170.,vRo.y));pe*=fo;alt*=fo;esp*=fo;}pe*=mix(vAb,1.,.25);alt*=vAb;
vec2 qe=(vW.xz-uE.xy)/uE.z+.5;if(qe.x>0.&&qe.y>0.&&qe.x<1.&&qe.y<1.)esp=max(esp,texture2D(tE,qe).r*smoothstep(0.,.08,min(min(qe.x,qe.y),min(1.-qe.x,1.-qe.y))));
diffuseColor.rgb=vec3(1.);`).replace('#include <normal_fragment_begin>', 'vec3 normal=normalize((viewMatrix*vec4(normalize(vec3(-pe.x,1.,-pe.y)),0.)).xyz);vec3 nonPerturbedNormal=normal;').replace('#include <opaque_fragment>', `
{vec3 V=normalize(-vRe);float D=length(vRe),sol=1.;vec3 n0=normalize(vec3(-pe.x,1.,-pe.y));
#if NUM_DIR_LIGHTS>0
{float w=clamp(dot(normal,directionalLights[0].direction),0.,1.);sol=clamp(reflectedLight.directDiffuse.r/max(w*directionalLights[0].color.r*.3183,1e-5),0.,1.);sol*=nube(vW);}
#endif
 vec2 cq=(vW.xz-uCo.xy)*uCo.zw;float ct=(cq.x<0.||cq.y<0.||cq.x>1.||cq.y>1.)?450.:texture2D(tC,cq).r*510.-60.;ct+=(vn(vW.xz/26.)-.5)*22.+(vn(vW.xz/8.)-.5)*7.;ct=max(ct,-4.5+2.*vn(vW.xz/5.));   // el mapa de la costa es basto: si aquí se ve agua, es agua
 // la pincelada del agua: trazos tumbados a tres tamaños, que inclinan la superficie
 vec2 w=mat2(.853,.523,-.523,.853)*vOl+uWo,wx=dFdx(w),wy=dFdy(w);w+=1.3*vec2(vn(vW.xz*.21+uT*.07),vn(vW.zx*.19-uT*.06));float cer=1.-smoothstep(14.,70.,D),med=smoothstep(8.,40.,D)*(1.-smoothstep(150.,420.,D)),lej=smoothstep(110.,360.,D)*(1.-smoothstep(1600.,4200.,D));
 vec4 t1=textureGrad(uTex,vec3(w*vec2(.30,.13)+vec2(0.,uT*.011),10.),wx*vec2(.30,.13),wy*vec2(.30,.13)),t2=textureGrad(uTex,vec3(w*vec2(.105,.040)+vec2(uT*.004,uT*.006),10.),wx*vec2(.105,.040),wy*vec2(.105,.040)),t3=textureGrad(uTex,vec3(w*vec2(.013,.0071)+vec2(0.,uT*.0014),10.),wx*vec2(.013,.0071),wy*vec2(.013,.0071));
 vec2 ps=(t1.rg-.5)*cer*.34+(t2.rg-.5)*(.16+med*.42)+(t3.rg-.5)*lej*.55;ps=mat2(.853,-.523,.523,.853)*ps*uTrazo;
 float to=(t1.a-.5)*cer*.9+(t2.a-.5)*(.35+med*.7)+(t3.a-.5)*lej*1.;
 // la racha riza el agua y la oscurece
 float ra=racha(vW.xz)*vAb*(1.-smoothstep(2500.,6000.,D));ps*=1.+ra*.9;to+=ra*-.38+(t2.b-1.)*ra*.25;
 // gotas de lluvia: aros pequeños que se abren
 if(uLluvia>.02&&D<40.){vec2 g=vW.xz*2.6,i=floor(g);float q=h21(i),f=fract(uT*1.7+q),d=length(fract(g)-.5-(vec2(h21(i+3.),h21(i+7.))-.5)*.4);ps+=normalize(fract(g)-.5+1e-3)*smoothstep(.05,.0,abs(d-f*.42))*(1.-f)*.8*uLluvia*(1.-smoothstep(15.,40.,D));}
 vec3 n=normalize(n0+vec3(ps.x,0.,ps.y));float nv=max(dot(n,V),0.02),h=clamp(alt/max(uHs,.6),-1.,1.);
 float cara=dot(n0.xz,normalize(V.xz+1e-4));
 float so=smoothstep(170.,8.,ct);vec3 hondo=mix(cHondo,cMedio,so*.75),medio=mix(cMedio,cClaro,so*.8);
 vec3 c=mix(hondo,medio,clamp(.40+h*.42+cara*1.35+to*.62*uTrazo,0.,1.));c*=mix(vec3(.62,.70,.80),vec3(1.),sol*.75+.25);c*=mix(vec3(1.),vec3(.50,.60,.70),ra);c*=.30+.27*dot(cSol,vec3(.33));
 // la luz atraviesa la cresta
 float con=.35+.65*pow(max(dot(-V,normalize(vec3(uSol.x,.15,uSol.z))),0.),2.);c+=cClaro*cSol*clamp(h*.85+cara*1.3+to*.3-.18,0.,1.)*con*.36*sol*(1.-smoothstep(200.,900.,D));
 // arena clara bajo el agua de la orilla
 c=mix(c,vec3(.62,.56,.36)*(cSol*(.46*max(uSol.y,0.)*(.35+.65*sol))+cCielo*.74)*(.86+.28*vn(vW.xz*1.3+ps*3.))*mix(vec3(.55,1.,.92),vec3(.74,.92,.90),smoothstep(20.,-2.,ct)),smoothstep(30.,-2.,ct)*.86);
 vec3 R=reflect(-V,n);R.y=abs(R.y)+.02;R=normalize(R);float F=(.025+.72*pow(1.-nv,4.2))*(1.-.45*ra);F*=mix(1.,.72,smoothstep(300.,3000.,D))*mix(.30,1.,smoothstep(-6.,30.,ct));vec3 cie=cieloLiso(R);c=mix(c,cie,clamp(F,0.,.80));
 float gl=max(dot(R,uSol),0.);c+=cSol*(min(pow(gl,260.)*2.2,1.3)*smoothstep(.40,.62,t1.a*cer+t2.a*(1.-cer))+pow(gl,38.)*.10)*sol*(1.-uGris);
 // junto al casco: sombra de contacto y un cordón de espuma
 c*=mix(.42,1.,smoothstep(-.05,1.5,casco));esp=max(esp,smoothstep(.34,.05,casco+(vn(vW.xz*2.3+uT*.5)-.5)*.28)*.92);
 // espuma: encaje de burbujas que se deshace por los bordes
 float e1=texture(uTex,vec3(vOl*.16+ps*.1,11.)).r,e2=texture(uTex,vec3(vOl*.047+7.,11.)).a,e3=texture(uTex,vec3(vOl*.55,11.)).r;float pat=mix(e2*.62+e1*.38,e1*.55+e3*.45,cer);
 // rompiente: la cresta se vuelve blanca al llegar y deja encaje detrás
 esp=max(esp,smoothstep(.45,.95,vRo.x)*smoothstep(62.,30.,vRo.y));esp=max(esp,.55*smoothstep(46.,6.,vRo.y)*smoothstep(-20.,0.,vRo.y)*(.45+.55*vAb)*smoothstep(.35,.7,e2+vRo.x*.4));
 float or=smoothstep(6.5,1.5,abs(ct-3.-3.2*sin(uT*.45+vn(vW.xz/22.)*5.)))*.95;esp=max(esp,or*(1.-smoothstep(900.,2600.,D)));
 esp*=mix(.62,1.,smoothstep(.25,.65,e2))*mix(1.,.82,cer);float f=smoothstep(.0,.26,esp*1.10-(1.-pat)*1.06),fv=smoothstep(.0,.5,esp*1.05-(1.-pat)*.55);
 vec3 bl=mix(vec3(.80,.86,.84),vec3(1.),.5+.5*pat)*(cSol*.34*mix(.3,1.,sol)*(.6+.6*max(dot(n0,uSol),0.))+cCielo*.55);
 esp=max(esp,0.);c=mix(c,mix(cClaro,bl,.5),fv*.45);c=mix(c,bl,f*.94);
 for(int i=0;i<6;i++){vec3 q=uFar[i].xyz-vW;float d=length(q);float fe=uFar[i].w*pow(max(dot(R,q/d),0.),90.)*1.2/(1.+d*.05)*mix(.05,1.,smoothstep(-4.,34.,ct));c+=vec3(1.,.55,.2)*fe*.22/(1.+fe*.22);}
 gl_FragColor=vec4(aire(c,D,-V),1.);}`).replace('#include <tonemapping_fragment>','').replace('#include <colorspace_fragment>','').replace('#include <fog_fragment>',''); if (MODO.simple) s.fragmentShader = '#define SIMPLE\n' + s.fragmentShader; };
  const m = new THREE.Mesh(rejilla(malla, 9, .5), mat); m.frustumCulled = false; m.receiveShadow = true; escena.add(m);
  const sube = (t, f) => { const d = t.image.data; if (flota) for (let q = 0; q < N * N; q++) f(d, q * 4, q, v => v); else for (let q = 0; q < N * N; q++) f(d, q * 4, q, H); t.needsUpdate = true; };
  // gotas de espuma que van a la estela: nacen en la proa y en la popa, se abren hacia los lados
  const NP = 420, P = Array.from({ length: NP }, () => ({ v: 0 })); let ip = 0; const pg = new THREE.BufferGeometry(), pp = new Float32Array(NP * 3), pa = new Float32Array(NP * 2); pg.setAttribute('position', new THREE.BufferAttribute(pp, 3)); pg.setAttribute('d', new THREE.BufferAttribute(pa, 2));
  const es = new THREE.Scene(), eC = new THREE.OrthographicCamera(-.5, .5, .5, -.5, 0, 1), fm = new THREE.ShaderMaterial({ uniforms: { a: { value: null }, o: { value: new THREE.Vector2() }, b: { value: 0 } }, vertexShader: 'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy*2.,0.,1.);}', fragmentShader: 'varying vec2 u;uniform sampler2D a;uniform vec2 o;uniform float b;void main(){vec2 q=u+o;float v=(q.x<0.||q.y<0.||q.x>1.||q.y>1.)?0.:texture2D(a,q).r;gl_FragColor=vec4(vec3(max(v-b,0.)),1.);}', depthTest: false, depthWrite: false });
  const fondo = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), fm); fondo.frustumCulled = false; es.add(fondo); const pt = new THREE.Points(pg, new THREE.ShaderMaterial({ transparent: true, blending: THREE.CustomBlending, blendEquation: THREE.MaxEquation, blendSrc: THREE.OneFactor, blendDst: THREE.OneFactor, depthTest: false, depthWrite: false, vertexShader: 'attribute vec2 d;varying float f;void main(){f=d.y;gl_Position=vec4(position.xy*2.,0.,1.);gl_PointSize=d.x;}', fragmentShader: 'varying float f;void main(){float q=length(gl_PointCoord-.5)*2.;gl_FragColor=vec4(vec3(f*smoothstep(1.,.35,q)),1.);}' })); pt.frustumCulled = false; pt.renderOrder = 2; es.add(pt);
  let deuda = 0, borra = 0;
  return { malla: m, U,
    // sube a la tarjeta lo calculado; cual: qué cascadas han cambiado
    olas(cual) { U.uHs.value = Math.max(.4, mar.altura3() * .5); mar.c.forEach((c, i) => { if (cual && !cual[i]) return; sube(D[i], (d, a, q, H) => { d[a] = H(c.dx[q]); d[a + 1] = H(c.h[q]); d[a + 2] = H(c.dz[q]); d[a + 3] = 0; }); sube(S[i], (d, a, q, H) => { d[a] = H(c.sx[q]); d[a + 1] = H(c.sz[q]); d[a + 2] = H(c.espuma[q]); d[a + 3] = H(c.h[q]); }); }); },
    // barcos: [{ grupo, x, z, rumbo, v }] del más cercano al más lejano; foco: el propio
    cuadro(cam, barcos, foco, dt) {
      U.uC.value.setFromMatrixPosition(cam.matrixWorld); U.nB.value = Math.min(MAXB, barcos.length); for (let i = 0; i < U.nB.value; i++) { const c = barcos[i].V.casco; U.iB.value[i].copy(barcos[i].grupo.matrixWorld).invert(); U.uBa.value[i].set(c.z0, 1 / (c.z1 - c.z0), c.y0, 1 / (c.y1 - c.y0)); U.uFi.value[i].set(c.fila, c.ny); }
      deuda += dt; borra += dt; if (deuda < 1 / 32) return; const h = Math.min(deuda, .1); deuda = 0; const paso = ES / EP, nx = Math.round(foco.x / paso) * paso, nz = Math.round(foco.z / paso) * paso;
      for (const b of barcos) { if (b.v < .4 || Math.hypot(b.x - foco.x, b.z - foco.z) > ES * .55) continue; const c = Math.cos(b.rumbo), s = Math.sin(b.rumbo), f = Math.min(1, b.v / 7), R = b.V.proa - .3; for (let k = 0; k < 9; k++) { const p = P[ip = (ip + 1) % NP], popa = k > 5, lado = k & 1 ? 1 : -1, z = popa ? b.V.popa - Math.random() : R - Math.random() * R * (k > 3 ? 1.71 : .34), x = popa ? (Math.random() * 2 - 1) * 1.5 : lado * (z > R * .65 ? .25 + (R - z) * (b.V.medio - .25) * 2.6 / R : b.V.medio + Math.random() * .3); const l = popa ? (Math.random() - .5) * .5 : lado * (.55 + Math.random() * .5) * b.v * .26; p.x = b.x + c * x + s * z; p.z = b.z - s * x + c * z; p.vx = c * l + s * b.v * .10; p.vz = -s * l + c * b.v * .10; p.v = p.t = popa ? 1.2 : 1.6 + Math.random() * 1.6; p.f = f * (popa ? .85 : k > 3 ? .55 : 1.3); p.r = popa ? 3.2 : k > 3 ? 1.9 : 3.; } }
      for (let i = 0; i < NP; i++) { const p = P[i]; if (p.v > 0) { p.v -= h; p.x += p.vx * h; p.z += p.vz * h; const q = Math.exp(-h * .5); p.vx *= q; p.vz *= q; } const k = p.v > 0 ? p.v / p.t : 0; pp[i * 3] = k ? (p.x - nx) / ES : 9; pp[i * 3 + 1] = k ? (p.z - nz) / ES : 9; pa[i * 2] = k ? (p.r + (1 - k) * 1.4) * EP / ES * .8 : 0; pa[i * 2 + 1] = k ? p.f * Math.min(1, k * 1.6) : 0; }
      pg.attributes.position.needsUpdate = pg.attributes.d.needsUpdate = true; const baja = Math.floor(borra * 255 / 9); borra -= baja * 9 / 255; fm.uniforms.a.value = ea.texture; fm.uniforms.b.value = baja / 255; fm.uniforms.o.value.set((nx - ec.x) / ES, (nz - ec.y) / ES); ec.set(nx, nz);
      const ac = r.autoClear; r.autoClear = false; r.setRenderTarget(eb); r.render(es, eC); r.setRenderTarget(null); r.autoClear = ac;[ea, eb] = [eb, ea]; U.tE.value = ea.texture; U.uE.value.set(nx, nz, ES); } };
}
