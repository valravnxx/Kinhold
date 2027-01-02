// Kinhold 2 — el acabado pintado. La pintura es de cada cosa: su pincelada, su relieve, su sombra de rincón y su luz.
// No hay nada que repinte la pantalla al final: allí solo se revela la imagen (y, si se quiere, una línea fina).
import * as THREE from 'three'; import { RACHA_GLSL } from '../logica/rachas.js';
// la penumbra de three va punteada; aquí se quiere lisa
THREE.ShaderChunk.shadowmap_pars_fragment = THREE.ShaderChunk.shadowmap_pars_fragment.replaceAll('interleavedGradientNoise( gl_FragCoord.xy )', '.21');
const V4 = n => Array.from({ length: n }, () => new THREE.Vector4());
// lo que un golpe hace en la pantalla: uIm, dónde (0 a 1), tirón hacia ahí y bordes de color; uIn, cuánto se apaga lo demás (x) y el azar del grano (w); uRo, el borde rojo de quien lo recibe
export const IM = { uIm: { value: new THREE.Vector4(.5, .5, 0, 0) }, uIn: { value: new THREE.Vector4() }, uRo: { value: 0 } };
export const PU = {   // lo que comparten todos los materiales
  uGol: { value: new THREE.Vector4() }, uCu: { value: new THREE.Vector4() }, cGol: { value: new THREE.Vector3(1, .9, .7) },
  uSol: { value: new THREE.Vector3(0, 1, 0) }, cSol: { value: new THREE.Color() }, cCielo: { value: new THREE.Color() }, cRebote: { value: new THREE.Color() }, cAlto: { value: new THREE.Color() }, cBajo: { value: new THREE.Color() }, cNube: { value: new THREE.Color() }, cPanza: { value: new THREE.Color() },
  cAire: { value: new THREE.Color() }, cHondo: { value: new THREE.Color() }, cMedio: { value: new THREE.Color() }, cClaro: { value: new THREE.Color() }, uNoche: { value: 0 }, uGris: { value: 0 }, uT: { value: 0 }, uTrazo: { value: 1 }, uTex: { value: null }, uObC: { value: null }, uObN: { value: null }, uBajo: { value: 0 }, uCasaI: { value: new THREE.Matrix4() }, uCasaC: { value: new THREE.Vector4() }, uCasaD: { value: 0 }, uCam: { value: new THREE.Vector3() }, uFar: { value: Array.from({ length: 8 }, () => new THREE.Vector4()) }, uMojado: { value: 0 }, uLluvia: { value: 0 }, uDir: { value: 0 }, uOr: { value: new THREE.Vector2() }, uWo: { value: new THREE.Vector2() }, uNub: { value: 0 }, uLoc: { value: new THREE.Vector4(0, 0, 1, 0) },
  // los vanos: puertas, ventanas y escotillas por las que entra (o sale) la luz. uV0 centro y fuerza, uV1 ancho, uV2 alto, uV3 hacia dónde va y si es ventana con travesaños
  uV0: { value: V4(6) }, uV1: { value: V4(6) }, uV2: { value: V4(6) }, uV3: { value: V4(6) }, uVN: { value: 0 }, cVano: { value: new THREE.Color() }, uInt: { value: 0 }, uPe: { value: V4(4) }, uPN: { value: 0 }, uTel: { value: 1 } };
export const VANO = `
uniform vec4 uV0[6],uV1[6],uV2[6],uV3[6];uniform int uVN;uniform vec3 cVano;
// cuánta luz del vano i llega a p: se sigue la luz hacia atrás hasta el hueco. El borde nace nítido y se ablanda con la distancia
float vano(int i,vec3 p){vec3 q=p-uV0[i].xyz,d=uV3[i].xyz,nr=cross(uV1[i].xyz,uV2[i].xyz);float dn=dot(d,nr),t=dot(q,nr)/dn;if(t<0.)return 0.;vec3 h=q-d*t;float a=dot(h,uV1[i].xyz),b=dot(h,uV2[i].xyz),s=.035+t*.075;
 float m=smoothstep(uV1[i].w+s,uV1[i].w-s,abs(a))*smoothstep(uV2[i].w+s,uV2[i].w-s,abs(b));
 if(m>0.&&uV3[i].w>.5){float g=.022+t*.03,k=clamp(.022/g*1.35,0.,1.);vec2 e=abs(vec2(a,mod(b/uV2[i].w*1.5+3.,1.)-.5));e.y=(.5-e.y)*uV2[i].w/1.5;m*=1.-k*.85*max(1.-smoothstep(.012,.012+g,e.x),1.-smoothstep(.010,.010+g,e.y));}
 return m*uV0[i].w*exp(-t*.13);}
`;
// las calidades bajas: el ruido sale de una textura en vez de calcularse, no hay sombra de nubes y el bucle de luces es corto
export const MODO = { simple: false }; const SIMPLE = f => MODO.simple ? '#define SIMPLE\n' + f : f;
const RUIDO = (() => { let h = 9; const d = new Uint8Array(65536).map(() => (h = Math.imul(h ^ h >>> 15, 1 | h) + 0x6D2B79F5 | 0, (h ^ h >>> 13) & 255)), t = new THREE.DataTexture(d, 256, 256, THREE.RedFormat); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.magFilter = t.minFilter = THREE.LinearFilter; t.needsUpdate = true; return t; })(); PU.uRu = { value: RUIDO };
export const GLSL = `uniform sampler2D uRu;
uniform vec3 uSol,cSol,cCielo,cRebote,cAlto,cBajo,cNube,cPanza,cAire,uCam;uniform float uNoche,uGris,uT,uTrazo,uMojado;uniform highp sampler2DArray uTex;uniform vec4 uFar[8];uniform vec4 uGol,uCu;uniform vec3 cGol;uniform vec4 uLoc;uniform float uLluvia,uDir,uNub;uniform vec2 uOr,uWo;
#ifndef SIMPLE
${VANO}
#endif
float h21(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
#ifdef SIMPLE
float vn(vec2 x){vec2 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return texture2D(uRu,(i+f+.5)/256.).r;}
#else
float vn(vec2 x){vec2 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(h21(i),h21(i+vec2(1,0)),f.x),mix(h21(i+vec2(0,1)),h21(i+vec2(1,1)),f.x),f.y);}
#endif
${RACHA_GLSL}
// sombra de las nubes, que corre con el viento por tierra, barco y mar
float nube(vec3 p){
#ifdef SIMPLE
return 1.;
#endif
if(uNub<.01)return 1.;vec2 q=(p.xz-uSol.xz/max(uSol.y,.2)*p.y-vec2(sin(uDir),cos(uDir))*uT*5.)*.026;float n=vn(q)*.62+vn(q*2.3+4.)*.27+vn(q*5.1)*.11;return 1.-uNub*smoothstep(.56,.72,n);}
vec3 aire(vec3 c,float d,vec3 dir){float k=1.-exp(-max(d-mix(60.,20.,uLluvia),0.)/mix(mix(5200.,2100.,uGris),520.,uLluvia));vec3 a=mix(cAire,cSol*.5,.30*pow(max(dot(dir,uSol),0.),6.));return mix(c,a,k*.94);}
vec3 cieloLiso(vec3 d){float e=max(d.y,0.);vec3 c=mix(cBajo,cAlto,pow(smoothstep(-.03,.55,e),.62));c+=cSol*(.10*pow(max(dot(d,uSol),0.),8.)+.22*pow(max(dot(d,uSol),0.),90.))*(1.-uGris*.8);return c;}
`;
// tipos: 0 madera, 1 pintada, 2 hierro, 3 cabo, 4 lona, 5 cal, 6 teja, 7 piedra, 8 arena, 9 hoja, 10 bronce, 11 vidrio, 12 luz, 13 liso
const LUZ = `
uniform float uSub,uInt;
#ifndef SIMPLE
uniform vec4 uPe[4];uniform int uPN;
// sombra blanda de la gente ante un farol: apretada junto a los pies y cada vez más ancha
float sombraGente(vec3 P,vec3 L){float s=1.;for(int k=0;k<uPN;k++){vec3 C=uPe[k].xyz;vec2 A=P.xz-C.xz,d=L.xz-P.xz;float dd=max(dot(d,d),1e-3),t=clamp(-dot(A,d)/dd,0.,1.),u=length(A+d*t),y=mix(P.y,L.y,t)-C.y,w=t*sqrt(dd),pe=.05+w*.22;
 s*=1.-uPe[k].w*smoothstep(.20+pe,.20-pe*.8,u)*smoothstep(1.78+pe*.6,1.62-pe,y)*smoothstep(-.25,.05,y)*max(smoothstep(.24,.40,length(A)),smoothstep(.12,.05,abs(P.y-C.y)))*(1.-smoothstep(1.6,4.5,w));}return s;}
float pies(vec3 P,vec3 n){float s=1.;for(int k=0;k<uPN;k++){vec2 A=P.xz-uPe[k].xz;s-=.42*uPe[k].w*exp(-dot(A,A)*9.)*smoothstep(.25,.02,abs(P.y-uPe[k].y));}return mix(1.,max(s,.4),smoothstep(.4,.8,n.y));}
#endif
vec3 luzPintada(vec3 alb,vec3 n,vec3 v,float sol,float ao,float brillo,float pule,float trans,vec3 P,float den){
 sol*=nube(P);
#ifndef SIMPLE
if(uPN>0)ao*=pies(P,n);
#endif
float nl=dot(n,uSol),l=clamp(nl*1.04+.02,0.,1.);l=mix(l,smoothstep(0.,.85,l),.35);
 // el hueco no se va a negro: se carga de color, como una veladura
 vec3 hondo=pow(max(alb,vec3(1e-4)),vec3(1.+.55*(1.-ao)));
 vec3 amb=mix(cRebote,cCielo,smoothstep(-.7,.8,n.y));amb*=mix(vec3(.30,.22,.20),vec3(1.),pow(ao,1.25));
 amb*=mix(vec3(1.),vec3(.95,.80,.66),den); // bajo cubierta el cielo entra solo por las escotillas
 amb*=mix(vec3(1.),vec3(.66,.62,.64),uInt);
 vec3 c=alb*cSol*l*sol+hondo*amb;
 c+=alb*cSol*trans*max(-nl,0.)*sol*vec3(1.05,.86,.60)+alb*cSol*trans*.16*sol;
 vec3 h=normalize(v+uSol);float s=pow(max(dot(n,h),0.),pule)*brillo*sol*step(0.,nl);c+=cSol*s;
 float fr=pow(1.-max(dot(n,v),0.),4.);c+=cieloLiso(reflect(-v,n))*fr*(.05+brillo*.5)*ao*(1.-den*.8);
 // el fogonazo de quien recibe: el cuerpo entero, dos o tres cuadros
 if(uCu.w>.004){float k=uCu.w*(1.-smoothstep(.72,1.,length((P-uCu.xyz)/vec3(.62,1.02,.62))));c+=(alb*1.5+vec3(.10,.07,.04))*k*(.35+1.9*pow(1.-clamp(dot(n,v),0.,1.),1.6));}
 // la luz de un golpe de sable: un instante, desde donde ha dado
 if(uGol.w>.004){vec3 q=uGol.xyz-P;float d=dot(q,q);float k=uGol.w*(max(dot(n,q)/sqrt(d+1e-4),0.)*.62+.38)/(1.+d*7.);k/=1.+k*.5;c+=(alb*.85+.02)*cGol*k;}
 for(int i=0;i<8;i++){if(uFar[i].w<.004)continue;vec3 q=uFar[i].xyz-P;float d=dot(q,q),k=uFar[i].w*max(dot(n,normalize(q))*.7+.3,0.)/(1.+d*.55);
#ifndef SIMPLE
if(uPN>0&&k>.015)k*=mix(1.,sombraGente(P,uFar[i].xyz),.95);
#endif
k/=1.+k*.45;c+=alb*mix(vec3(1.,.52,.18),vec3(1.,.62,.32),min(k*.5,1.))*k;}
#ifndef SIMPLE
 // lo que entra por los vanos: la mancha de luz, la claridad del hueco y el rebote de la mancha
 for(int i=0;i<uVN;i++){float w=uV0[i].w,ar=uV1[i].w*uV2[i].w*4.;vec3 d=uV3[i].xyz,q=uV0[i].xyz-P,b=uV0[i].xyz+d*(uV2[i].w*1.1+1.1)-P;float m=vano(i,P);c+=alb*cVano*m*(max(dot(n,-d),0.)*1.15+.10);
  float dq=dot(q,q),db=dot(b,b);c+=alb*cVano*w*ar*ao*(.17*max(dot(n,q/sqrt(dq))*.75+.25,0.)*smoothstep(-.2,.5,-dot(q,d))/(.5+dq*.42)+.050*vec3(1.05,.92,.74)*max(dot(n,b/sqrt(db))*.6+.4,0.)/(.6+db*.5));}
#endif
 return c;}
`;
// la mugre y el agua de quien friega (friega_vista.js): una textura por suelo, en las medidas del barco. R mugre, G agua, B limpio (hasta .5) o brea, A alto del suelo
const nadaF = new THREE.DataArrayTexture(new Uint8Array(4), 1, 1, 1); nadaF.needsUpdate = true; const freg = () => ({ uFre: { value: nadaF }, uFreR: { value: new THREE.Vector4() }, uFreB: { value: new THREE.Vector4() }, uFreL: { value: new THREE.Vector3() }, uFreD: { value: new THREE.Vector4() }, uFreSi: { value: 0 } });   // uFreSi: cuántos suelos. uFreL: el suelo y la banda de lo que brilla. uFreD: qué suelos están a cubierto
export const FRE = freg();
// Convierte un material Lambert en pintura. que: { trazos: usa uv+uv1 de las piezas, terreno, mapa, clase propia… }
export function pinta(mat, que = {}) {
  const antes = mat.onBeforeCompile; mat.customProgramCacheKey = () => 'p' + (MODO.simple ? 's' : '') + (MODO.sinSombra ? 'n' : '') + JSON.stringify(que); 
  mat.onBeforeCompile = (s, r) => { antes?.call(mat, s, r); Object.assign(s.uniforms, PU, { uSub: { value: 0 } }, que.friega ? FRE : {}, que.u ? mat.userData.u : {});
    s.vertexShader = s.vertexShader.replace('#include <common>', `#include <common>
varying vec3 vPw;${que.friega ? 'varying vec3 vFr;' : ''}${que.moja ? 'varying vec3 vLo;' : ''}${que.trazos || que.obra ? 'attribute vec2 uv1;varying vec2 vU;varying vec2 vM;' : ''}${que.terreno ? 'attribute vec4 pesos;varying vec4 vPe;' : ''}${que.tierra ? 'attribute float pesos;varying float vBo;' : ''}${que.viento ? 'uniform float uT;' : ''}`)
      .replace('#include <begin_vertex>', `#include <begin_vertex>
${que.friega ? 'vFr=position;' : ''}${que.moja ? 'vLo=position;' : ''}${que.trazos || que.obra ? 'vU=uv;vM=uv1;' : ''}${que.terreno ? 'vPe=pesos;' : ''}${que.tierra ? 'vBo=pesos;' : ''}${que.viento ? `{vec3 o=vec3(0.);
#ifdef USE_INSTANCING
o=instanceMatrix[3].xyz;
#endif
float k=smoothstep(2.,9.,position.y)*${que.viento.toFixed(2)};transformed.x+=k*(sin(uT*1.3+o.x*.3+o.z*.2)*.16+sin(uT*2.9+position.x*1.7+o.z)*.07);transformed.y+=k*sin(uT*2.3+position.x*2.+position.z*1.6+o.x)*.06;}` : ''}`)
      .replace('#include <project_vertex>', `#include <project_vertex>
{vec4 q=vec4(transformed,1.);
#ifdef USE_INSTANCING
q=instanceMatrix*q;
#endif
#ifdef USE_BATCHING
q=batchingMatrix*q;
#endif
vPw=(modelMatrix*q).xyz;}`);
    // en la tela, la cara que cuenta es la que miras, no la del triángulo: si no, el pujamen sale con un parche de otra luz
    if (que.vela) s.fragmentShader = s.fragmentShader.replace('#include <normal_fragment_begin>', '#include <normal_fragment_begin>\nif(dot(normal,vViewPosition)<0.)normal=-normal;');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>
varying vec3 vPw;${que.friega ? 'varying vec3 vFr;uniform highp sampler2DArray uFre;uniform vec4 uFreR,uFreB,uFreD;uniform vec3 uFreL;uniform float uFreSi;' : ''}${MODO.sinSombra && (que.piel || que.capa) ? 'uniform mat4 uCasaI;uniform vec4 uCasaC;uniform float uCasaD;' + (que.obra ? '' : 'uniform float uBajo;') : ''}${que.moja ? 'varying vec3 vLo;' : ''}${que.obra ? 'uniform highp sampler2DArray uObC,uObN;uniform float uBajo;uniform vec3 cMedio;' : ''}${que.trazos || que.obra ? 'varying vec2 vU;varying vec2 vM;' : ''}${que.terreno ? 'varying vec4 vPe;' : ''}${que.tierra ? 'varying float vBo;' : ''}
${GLSL}${LUZ}
const vec2 ES[14]=vec2[14](vec2(.42,.95),vec2(.40,.75),vec2(1.1),vec2(.62,.62),vec2(.45,.45),vec2(.36),vec2(.85),vec2(.60),vec2(.3),vec2(1.1),vec2(1.3),vec2(1.),vec2(1.),vec2(.8));
const float LA[14]=float[14](0.,1.,2.,3.,4.,5.,6.,7.,8.,9.,2.,5.,5.,5.);
// las derivadas, desde la cámara: a 8 km del origen, las del mundo no tienen decimales
vec3 relieve(vec3 n,vec3 p,vec3 q,float x,float y,float f){vec3 a=(vec4(-p,0.)*viewMatrix).xyz,b=(vec4(-q,0.)*viewMatrix).xyz;vec3 r1=cross(b,n),r2=cross(n,a);float d=dot(a,r1);vec3 g=sign(d)*(x*r1+y*r2);return normalize(abs(d)*n-g*f);}`)
      .replace('#include <opaque_fragment>', `
{vec3 V=normalize(cameraPosition-vPw),n=inverseTransformDirection(normal,viewMatrix);float D=distance(cameraPosition,vPw);vec3 alb=max(diffuseColor.rgb,0.);float ao=1.,bri=.03,pul=18.,tra=0.,emi=0.;
float sol=1.;
#if NUM_DIR_LIGHTS>0
{float q=dot(directionalLights[0].color,vec3(1.)),w=clamp(dot(normal,directionalLights[0].direction),0.,1.);sol=w>.001?clamp(dot(reflectedLight.directDiffuse,vec3(1.))/max(w*q*dot(BRDF_Lambert(diffuseColor.rgb),vec3(1.)),1e-6),0.,1.):${que.trans ? '1.' : '0.'};${que.trans ? 'sol=mix(1.,sol,.12+.68*smoothstep(.30,.85,w));' : ''}}
#endif
${que.trazos ? `float fz=vM.x;int ti=int(floor(fz));float se=fract(fz);ao=clamp(vM.y,0.,1.);if(ti==5||ti==7)ao=mix(ao,1.,.62);vec2 uu=vU*ES[ti]+se*vec2(3.7,9.1);if(ti==3)uu=vec2(vU.x*1.35,vU.y*7.5);vec4 t=texture(uTex,vec3(uu,LA[ti]));float cer=1.-smoothstep(10.,60.,D);
vec3 mu=mix(vec3(1.),t.rgb*2.,(ti==11||ti==12?0.:ti==13?.6:ti==4?.75:1.)*uTrazo*mix(.55,1.,cer));
alb*=mu*(1.+(se-.5)*(ti==0?.34:ti==6?.30:.10)*uTrazo);
if(ti==0){alb*=mix(vec3(1.),mix(vec3(.92,.96,1.06),vec3(1.08,.99,.86),fract(se*7.3)),.8*uTrazo);bri=.10;pul=22.;}
// gastado: los cantos salientes clarean y los rincones se ensucian
float ca=smoothstep(.93,1.,ao);if(ti<3||ti==7)alb=mix(alb,alb*1.28+.02,ca*(ti==1?.35:.22));alb*=mix(vec3(.60,.50,.44),vec3(1.),smoothstep(.0,.55,ao));
if(ti==1){bri=.16;pul=34.;}if(ti==2){bri=.42;pul=26.;}if(ti==10){bri=.9;pul=30.;}if(ti==11){bri=1.;pul=140.;alb*=.55;}if(ti==4){tra=.34;bri=.0;}if(ti==9){tra=.42;bri=.10;}if(ti==12)emi=mix(.55,3.4,uNoche);if(ti==5)alb=mix(alb,alb*vec3(1.05,.93,.78),smoothstep(.62,.45,ao)*.35);
vec3 dvx=dFdx(vViewPosition),dvy=dFdy(vViewPosition);vec2 dux=dFdx(uu),duy=dFdy(uu);if(D<45.&&ti!=11&&ti!=12)n=relieve(n,dvx,dvy,textureGrad(uTex,vec3(uu+dux,LA[ti]),dux,duy).a-t.a,textureGrad(uTex,vec3(uu+duy,LA[ti]),dux,duy).a-t.a,(ti==3?.030:ti==4?.006:.012)*uTrazo*(1.-smoothstep(12.,45.,D))*smoothstep(.22,1.1,length(fwidth(uu))*512.));` : ''}
${que.obra ? `// la obra del barco: 0 roble, 1 cubierta, 2 pintada, 3 brea, 4 hierro, 5 bronce, 6 cabo, 7 lona, 8 lana, 9 ladrillo, 10 liso, 11 cobre, 12 vidrio, 13 luz
int ti=int(floor(vM.x+.001));float se=fract(vM.x);ao=clamp(vM.y,0.,1.);bool vid=ti==12,lz=ti==13;float la=vid||lz?10.:float(ti),rug=.8,met=(ti==4||ti==5||ti==11)?1.:0.;vec3 base=alb;
{vec4 k=texture(uObC,vec3(vU,la)),q=texture(uObN,vec3(vU,la));vec3 t=k.rgb*k.rgb;if(!vid&&!lz){alb=mix(t,alb*t*2.,smoothstep(.3,.7,q.a));ao*=mix(1.,mix(.50,1.,k.a),1.-smoothstep(10.,45.,D));rug=q.b;
 // la vuelta de la luz por el grano: el relieve va con la veta de cada pieza
 vec3 p1=(vec4(-dFdx(vViewPosition),0.)*viewMatrix).xyz,p2=(vec4(-dFdy(vViewPosition),0.)*viewMatrix).xyz;vec2 u1=dFdx(vU),u2=dFdy(vU);vec3 a=cross(p2,n),b=cross(n,p1),T=a*u1.x+b*u2.x,B=a*u1.y+b*u2.y;float iv=inversesqrt(max(max(dot(T,T),dot(B,B)),1e-20));vec2 r=(q.rg*2.-1.)*(1.-smoothstep(18.,60.,D))*(ti==6?1.35:1.);n=normalize(n*sqrt(max(.05,1.-dot(r,r)))+(T*iv)*r.x+(B*iv)*r.y);}}
alb*=1.+(se-.5)*(ti==0?.40:ti==1?.34:ti==2?.16:.08);if(ti<2)alb*=mix(vec3(.90,.97,1.06),vec3(1.09,1.,.88),fract(se*7.3));
// lo que cambia de un palmo a otro: soles, humedades y manos de barniz, para que la baldosa no se repita a la vista

#ifndef SIMPLE
if(ti<4||ti==7||ti==10){vec2 g=vU*(ti<4?vec2(1.5,1.9):vec2(1.7))+se*57.;float m1=vn(g)*.62+vn(g*3.1+9.)*.38,m2=vn(g*.6+31.);float f=ti==7||ti==10?.5:1.;alb*=mix(1.,.70+.60*m1,f);if(ti<2)alb=mix(alb,vec3(dot(alb,vec3(.34,.50,.16)))*vec3(1.05,1.,.92),smoothstep(.50,.90,m2)*.45);rug=clamp(rug+(m1-.5)*.22,.05,1.);}
#endif

alb=mix(alb,alb*1.22+.012,smoothstep(.90,1.,ao)*(ti<3?.35:.1));alb*=mix(vec3(.62,.53,.47),vec3(1.),smoothstep(0.,.5,ao));
bri=mix(.42,.0,smoothstep(.15,.95,rug))*(met>.5?2.2:1.);pul=mix(110.,9.,sqrt(clamp(rug,0.,1.)));if(met<.5)bri*=1.-.7*smoothstep(12.,45.,D);if(ti==7)tra=.30;if(ti==8)bri=0.;
${que.vela ? `if(dot(n,V)<0.)n=-n;if(ti==7){float x=vU.x*1.1/.61,f=abs(fract(x)-.5)*2.,lj=1.-smoothstep(6.,55.,D);float co=smoothstep(.90,.93,f),hi=smoothstep(.035,.0,abs(f-.905))+smoothstep(.02,.0,abs(f-.99));float pz=h21(vec2(floor(x),3.));alb*=(1.+(pz-.5)*.10)*mix(1.,.86,co*.8)*(1.-hi*.30*lj);tra*=mix(1.,.55,co)*mix(.22,1.,smoothstep(.04,.42,dot(base,vec3(.3,.5,.2))));   // la lona teñida deja pasar menos sol que la cruda
 {vec2 w=vU*1.1;float g1=vn(w*.42+3.)*.6+vn(w*1.3+8.)*.4,g2=vn(vec2(w.x*2.6,w.y*.32)+21.)*.6+vn(vec2(w.x*7.,w.y*.8)+5.)*.4,g3=vn(w*.23+41.);alb*=mix(vec3(1.),vec3(.86,.78,.66),smoothstep(.46,.80,g1)*.75);alb*=mix(vec3(1.),vec3(.80,.75,.68),smoothstep(.58,.88,g2)*.55);alb=mix(alb,alb*1.10,smoothstep(.5,.8,g3));alb*=mix(vec3(.80,.76,.66),vec3(1.),smoothstep(0.,1.3,w.y+(g1-.5)*1.2));}
 if(se<.98){float r=1e3;for(int i=0;i<3;i++)r=min(r,abs(se-.005-.96*(.172+.138*float(i))));float fa=1.-smoothstep(.010,.012,r);alb*=mix(1.,.88,fa);tra*=mix(1.,.5,fa);}}` : ''}if(lz){emi=mix(1.5,4.2,uNoche)*(.9+.1*sin(uT*9.+se*40.)*sin(uT*5.3));bri=0.;}` : ''}
${que.terreno ? `ao=vPe.w;{vec2 p=vPw.xz;float pa=1.-abs(n.y);vec3 g=texture(uTex,vec3(p*.24,9.)).rgb*2.,g2=texture(uTex,vec3(p*.031+.3,9.)).rgb*2.,a8=texture(uTex,vec3(p*.21,8.)).rgb*2.,g3=texture(uTex,vec3(p*.0071,9.)).rgb*2.;vec3 ab=abs(n);vec3 r1=texture(uTex,vec3(vPw.zy*.10,7.)).rgb*2.,r2=texture(uTex,vec3(vPw.xy*.10,7.)).rgb*2.;vec3 ro=mix(r1,r2,ab.z/(ab.x+ab.z+1e-3));float lej=smoothstep(30.,220.,D);vec3 gg=mix(g*mix(vec3(1.),g2,.55),g2*mix(vec3(1.),g3,.6),lej);vec3 mu=mix(gg,mix(a8,texture(uTex,vec3(p*.03,8.)).rgb*2.,lej),vPe.y);mu=mix(mu,ro,vPe.x);
 // empedrado de la plaza: losas a hiladas, cada una con su tono y su junta
 if(vPe.z>.02&&D<160.){vec2 q=(vPw.xz-uLoc.xy);q=vec2(uLoc.z*q.x-uLoc.w*q.y,uLoc.w*q.x+uLoc.z*q.y);float f=floor(q.y/.92);q.x+=h21(vec2(f,3.))*5.+(vn(vPw.xz*2.)-.5)*.10;q.y+=(vn(vPw.zx*2.+9.)-.5)*.08;float an=1.15+.5*h21(vec2(f,8.)),c1=floor(q.x/an);vec2 e=vec2(fract(q.x/an)*an,fract(q.y/.92)*.92);float bo=min(min(e.x,an-e.x),min(e.y,.92-e.y)),ju=smoothstep(.012,.05,bo),t0=h21(vec2(c1,f)),fal=step(.88,h21(vec2(c1+5.,f)))*.85;float k=smoothstep(.15,.7,vPe.z+(vn(vPw.xz*.35)-.5)*.7)*(1.-fal)*(1.-smoothstep(70.,160.,D));vec3 lo=vec3(.42,.36,.27)*(.78+.44*t0)*mix(vec3(1.),r2.rgb*0.+texture(uTex,vec3(vPw.xz*.33,7.)).rgb*2.,uTrazo);alb=mix(alb,mix(alb*.55,lo/max(mu,vec3(.2)),ju),k);}alb*=mix(vec3(1.),mu,uTrazo);tra=.0;}` : ''}
${que.tierra ? `{vec2 p=vPw.xz,pl=p-uOr;vec3 vl=vec3(pl.x,vPw.y,pl.y);float y=vPw.y,q=vn(p/46.)*.5+vn(p/21.+7.)*.3+vn(p/8.3+3.)*.2,ta=sqrt(max(0.,1.-n.y*n.y))/max(n.y,.05),lej=smoothstep(60.,420.,D),muy=smoothstep(500.,2600.,D);
 float rq=vn(vec2(p.x+p.y*.4,y*2.2+p.y*.3)/13.)*.6+vn(vec2(p.y-p.x*.5,y*3.)/4.7)*.4,roca=smoothstep(.72,.84,ta+(q-.5)*.45+(rq-.5)*.55)*smoothstep(1.2,4.5,y),arena=(1.-smoothstep(1.7,3.3,y+(q-.5)*2.6))*(1.-roca),a1=vn(p/7.)*.5+vn(p/2.9+4.)*.5;
 float bo=smoothstep(.22,.29,vBo+.15*smoothstep(20.,120.,y)+(q-.5)*.34+(vn(p/120.+3.)-.5)*.30+(a1-.5)*.14)*smoothstep(2.4,5.,y)*(1.-roca)*smoothstep(.0,.05,vBo);
 
#ifdef SIMPLE
vec3 g1=texture(uTex,vec3(p*.031+.3,9.)).rgb*2.,g2=texture(uTex,vec3(p*.0065,9.)).rgb*2.;vec3 hie=mix(g1*mix(vec3(1.),g2,.6),g2,muy);
#else
vec3 g0=texture(uTex,vec3(pl*.24,9.)).rgb*2.,g1=texture(uTex,vec3(p*.031+.3,9.)).rgb*2.,g2=texture(uTex,vec3(p*.0065,9.)).rgb*2.,g3=texture(uTex,vec3(p*.0017+.2,9.)).rgb*2.;
 vec3 hie=mix(mix(g0*mix(vec3(1.),g1,.55),g1*mix(vec3(1.),g2,.6),lej),g2*mix(vec3(1.),g3,.6),muy);
#endif
 vec3 ab=abs(n);float az=ab.z/(ab.x+ab.z+1e-3);
#ifdef SIMPLE
vec3 ro=texture(uTex,vec3(vec2(vPw.x+vPw.z,vPw.y*1.6)*.019,7.)).rgb*2.;ro*=ro;vec3 ar=texture(uTex,vec3(p*.03,8.)).rgb*2.;
#else
vec3 r0=mix(texture(uTex,vec3(vl.zy*.10,7.)).rgb,texture(uTex,vec3(vl.xy*.10,7.)).rgb,az)*2.,r1=mix(texture(uTex,vec3(vPw.zy*.019,7.)).rgb,texture(uTex,vec3(vPw.xy*.019,7.)).rgb,az)*2.;vec3 ro=mix(r0*mix(vec3(1.),r1,.7),r1*r1,lej);
 vec3 ar=mix(texture(uTex,vec3(pl*.21,8.)).rgb,texture(uTex,vec3(p*.03,8.)).rgb,lej)*2.;
#endif
 vec3 v1=vec3(.085,.135,.034),v2=vec3(.165,.205,.058),v3=vec3(.300,.262,.120),hc=mix(v1,v2,smoothstep(.34,.66,vn(p/170.)*.6+q*.4));hc=mix(hc,v3,smoothstep(.56,.80,vn(p/310.+31.)*.7+q*.3)*.65);
 // la copa del monte: bultos con su luz y su sombra, más chicos cuanto más cerca
 float c1=vn(p/5.2),c2=vn(p/11.+5.),c3=vn(p/38.+8.);float co=mix(c1*.55+c2*.45,c2*.45+c3*.55,muy);vec3 sel=mix(vec3(.016,.040,.014),vec3(.090,.142,.038),smoothstep(.25,.75,co))*mix(vec3(.80,.95,1.05),vec3(1.25,1.08,.72),smoothstep(.3,.7,vn(p/95.+2.)));
 alb=hc*mix(vec3(1.),hie,uTrazo);alb=mix(alb,sel*mix(vec3(1.),hie,.55*uTrazo),bo);
 vec3 pie=mix(vec3(.235,.190,.140),vec3(.420,.345,.250),smoothstep(.3,.7,vn(vec2(p.x+p.y,y*2.6)/19.)));pie*=mix(1.,.72,smoothstep(.45,.75,vn(vec2((p.x-p.y)*.05,y*.42))));alb=mix(alb,pie*mix(vec3(1.),ro,uTrazo),roca);
 vec3 ac=mix(vec3(.76,.62,.38),vec3(.66,.50,.27),smoothstep(.35,.75,q));alb=mix(alb,ac*mix(vec3(1.),ar,uTrazo),arena);
 // la orilla: arena mojada, y verdín al pie de la roca
 alb*=mix(vec3(.60,.56,.52),vec3(1.),smoothstep(.15,1.05,y+(q-.5)*.7));
 ao=mix(1.,mix(.55,1.,co),bo);n=normalize(n+bo*(1.-muy*.6)*.55*vec3(vn(p/5.2+vec2(.35,0.))-vn(p/5.2-vec2(.35,0.)),0.,vn(p/5.2+vec2(0.,.35))-vn(p/5.2-vec2(0.,.35)))*-2.4);tra=.0;bri=.01;}` : ''}
${que.planta ? 'ao=mix(.55,1.,smoothstep(-.6,.7,n.y));alb=pow(max(alb,1e-4),vec3(.86))*vec3(1.42,1.50,1.0);tra=.45;' : ''}
${que.piel ? 'bri=.06;pul=14.;\n#ifdef USE_MAP\nalb*=mix(vec3(1.),texture(uTex,vec3(vMapUv*3.1,5.)).rgb*2.,'+(que.capa==='ojos'?'0.':que.capa?'.45':'.40')+'*uTrazo);\n#endif\nao=.92;tra=.05;' : ''}
${{ tela: 'bri=.02;pul=10.;ao=mix(.62,1.,smoothstep(.04,.50,kq.r));tra=.08;', barba: 'bri=mix(.16,.05,kq.g)*smoothstep(.12,.45,kq.r);pul=22.;ao=mix(.50,1.,smoothstep(.06,.50,kq.r));tra=.10;', pelo: 'bri=mix(.30,.05,kq.g)*smoothstep(.12,.45,kq.r);pul=26.;ao=mix(.45,1.,smoothstep(.06,.50,kq.r));tra=.10;', cuero: 'bri=.20;pul=24.;ao=mix(.6,1.,smoothstep(.04,.50,kq.r));', hebilla: 'bri=kq.g>.6?.95:.28;pul=kq.g>.6?46.:30.;ao=mix(.6,1.,smoothstep(.04,.50,kq.r));', ojos: 'bri=1.1;pul=150.;ao=.86;' }[que.capa] || ''}
${que.moja && que.obra ? `// por fuera, el costado chorrea: hierro y tanino bajo cada herraje, y la franja de sal y verdín junto al agua
if(ti<4&&abs(n.y)<.75&&abs(vLo.x)>.9){float c1=vn(vec2(vLo.z*5.3,vLo.y*.35+3.)),c2=vn(vec2(vLo.z*17.,vLo.y*.7)),ch=smoothstep(.56,.92,c1*.6+c2*.4+.10*vn(vLo.zy*vec2(41.,3.)));float fu=smoothstep(.2,.9,abs(n.x)+abs(n.z)*.6);alb*=mix(vec3(1.),vec3(.60,.50,.42),ch*.62*fu*smoothstep(3.4,1.2,vLo.y));float ola=vn(vLo.zz*vec2(1.3,.2))*.16+vn(vLo.zy*vec2(9.,5.))*.10,h=vLo.y-ola;alb=mix(alb,alb*vec3(.50,.58,.42),(1.-smoothstep(.02,.26,h))*.75*fu);alb=mix(alb,vec3(.55,.53,.48)*(.6+.4*c2),smoothstep(.20,.30,h)*(1.-smoothstep(.30,.52,h))*.26*fu*smoothstep(.3,.7,c2));}` : ''}
${que.friega ? `if(uFreSi>.5&&n.y>.6&&ti<2){vec2 q=(vFr.xz-uFreR.xy)*uFreR.zw;vec4 f=vec4(0.);float en=0.,cu=0.,pi_=-1.;if(q.x>0.&&q.x<1.&&q.y>0.&&q.y<1.)for(int i=0;i<4;i++){if(float(i)>=uFreSi)break;vec4 g=textureLod(uFre,vec3(q,float(i)),0.);if(abs(vFr.y-(g.a*10.-3.5))<.12){f=g;en=1.;cu=uFreD[i];pi_=float(i);}}if(en>.5){
 float a1=vn(vFr.xz*7.)*.6+vn(vFr.xz*19.+3.)*.4,a2=vn(vFr.xz*vec2(38.,9.)+7.),a3=vn(vFr.xz*2.3+11.),m=f.r*3.,bz=f.b+.16*(a1-.5)+.06*(a2-.5),br=smoothstep(.53,.80,bz),bn=smoothstep(.72,.98,bz),li=smoothstep(.15,.5,min(f.b,.5))*(1.-smoothstep(.5,.55,f.b));
 // limpia: la madera clarea y pierde el gris
 alb=mix(alb,alb*mix(vec3(1.50,1.40,1.24),vec3(1.95,1.90,1.80),cu)+mix(vec3(.030,.024,.014),vec3(.075,.066,.050),cu),li*.85);
 // mugre: barro seco, más cargado en las juntas y a corros
 float k=smoothstep(.02,1.05,m*(.55+.9*a1)),su=dot(alb,vec3(.33));vec3 ba=mix(vec3(.205,.176,.140),vec3(.345,.300,.236),a3*.6+a2*.4);alb=mix(alb,ba*(.50+.35*a2+.30*a1)*(.55+smoothstep(.02,.22,su)*.75),k*.94);bri*=1.-k;
 // brea: parda y rala en el borde, más cargada en medio, con la veta y las juntas debajo y brillo de grasa
 {vec3 vt=alb*(.55+.9*a2);alb=mix(alb,mix(vt*vec3(.46,.36,.27),vt*vec3(.24,.19,.15)+vec3(.012,.008,.005),bn),br*.94);bri=mix(bri,.30,br*bn);pul=mix(pul,34.,br);}
 // mojada: oscura, y brilla
 float w=smoothstep(.12,.62,f.g+.22*(a1-.5))*(1.-br);alb*=mix(vec3(1.),mix(vec3(.64,.50,.38),vec3(.50,.37,.27),cu),w);bri=mix(bri,1.05,w*(.55+.45*a3));pul=mix(pul,120.,w);n=normalize(mix(n,vec3((a1-.5)*.10,1.,(a2-.5)*.06),w*.8));
 // lo poco que falta, marcado
 if(pi_!=uFreL.x||vFr.x*uFreL.y<-.03){}else if(uFreB.z>2.5){if(vFr.z>uFreB.x&&vFr.z<uFreB.y){float o=(vFr.z-mix(uFreB.x-.8,uFreB.y+.8,uFreB.w))/.55;float r=exp(-o*o);emi=max(emi,r*.55);alb=mix(alb,vec3(1.,.93,.74),r*.45);}}else if(uFreB.z>.5&&vFr.z>uFreB.x+.07&&vFr.z<uFreB.y-.07){float r=uFreB.z<1.5?smoothstep(.02,.10,f.r):smoothstep(.10,.40,f.g);emi=max(emi,r*(.10+.55*uFreB.w));alb=mix(alb,vec3(1.,.72,.22),r*(.18+.40*uFreB.w));}}}` : ''}
${que.moja ? `{float ch=vn(vLo.xz*.9)*.6+vn(vLo.xz*2.7+4.)*.4,mo=clamp(max(uMojado*smoothstep(-5.,5.,vLo.z),uLluvia),0.,1.),k=smoothstep(1.02-mo,1.30-mo,ch+.12*n.y)*smoothstep(.1,.7,n.y);alb*=mix(1.,.48,k);bri=mix(bri,.95,k);pul=mix(pul,95.,k);}` : ''}
${que.medio || ''}
${MODO.sinSombra && que.pue && que.pue !== 1 ? 'sol*=1.-casa*.85;' : ''}${MODO.sinSombra && (que.obra || que.piel || que.capa) ? 'sol*=1.-uBajo*.92;' : ''}${MODO.sinSombra && (que.piel || que.capa) ? '{vec3 q=(uCasaI*vec4(vPw,1.)).xyz;if(q.x>uCasaC.x&&q.z>uCasaC.y&&q.x<uCasaC.z&&q.z<uCasaC.w)sol*=1.-uCasaD*.85;}' : ''}
${que.obra ? `vec3 c=luzPintada(alb,n,V,sol,ao,bri,pul,tra,vPw,uBajo)+alb*emi*vec3(1.25,.80,.42);
if(met>.5){vec3 R=reflect(-V,n);c+=alb*mix(cRebote*.5,cieloLiso(R),smoothstep(-.25,.35,R.y))*mix(.75,.12,rug)*ao*(1.-uBajo*.75);}
if(vid){float f=.06+.94*pow(1.-abs(dot(n,V)),5.);vec3 R=reflect(-V,n);vec3 h=mix(cRebote*.3,cieloLiso(R),smoothstep(-.2,.2,R.y));c=se>.5?mix(mix(cMedio*.8,cieloLiso(-V),smoothstep(-.12,.02,-V.y))*.62,h,f*.4)+alb*.02:mix(vec3(.012,.018,.020)+vec3(1.,.50,.16)*uNoche*.9*(.8+.2*sin(uT*3.)),h,clamp(f*1.3+.10,0.,1.));}` : 'vec3 c=luzPintada(alb,n,V,sol,ao,bri,pul,tra,vPw,0.)+alb*emi*vec3(1.25,.82,.42);'}
c=aire(c,D,-V);if(!(c.r>=0.&&c.g>=0.&&c.b>=0.))c=alb*(cSol*.4+cCielo*.6);gl_FragColor=vec4(min(c,vec3(60.)),1.);${que.tras || ''}}`).replace('#include <tonemapping_fragment>', '').replace('#include <colorspace_fragment>', '').replace('#include <fog_fragment>', ''); s.fragmentShader = SIMPLE(s.fragmentShader); };
  return mat;
}
// ---- el cielo: una bóveda con nubes pintadas a brochazos anchos
export function crearCielo() {
  const m = new THREE.ShaderMaterial({ uniforms: PU, defines: MODO.simple ? { SIMPLE: 1 } : {}, side: THREE.BackSide, depthWrite: false, depthTest: true, vertexShader: 'varying vec3 d;void main(){d=position;vec4 p=projectionMatrix*mat4(mat3(modelViewMatrix))*vec4(position,1.);gl_Position=p.xyww;}', fragmentShader: `varying vec3 d;${GLSL}
float fb(vec2 p){float a=.5,s=0.;for(int i=0;i<5;i++){s+=a*vn(p);p=mat2(1.6,1.2,-1.2,1.6)*p+7.;a*=.5;}return s/.97;}
float den(vec2 p){float b=vn(p*vec2(.55,.9)+3.),c=fb(p*1.5);float cel=0.;return smoothstep(.0,1.,(b*.62+c*.62-mix(.60,.36,uGris))*2.7);}
// nubes de cúmulo: base plana y bultos, con la luz de un lado. Todo lo que se sortea sale de cm, el número de nube dando la vuelta: si no, el cielo se cose a la vista donde se cierra el giro
vec2 cumulo(vec2 q,float s){float w=floor(q.x),m=0.,l=0.;for(int k=-1;k<=1;k++){float c=w+float(k),cm=mod(c,s),a=h21(vec2(cm,s));vec2 Q=vec2(q.x-c+cm,q.y);if(a<mix(.30,.0,uGris))continue;float cx=c+.25+.5*h21(vec2(cm,s+1.)),g=.38+.75*h21(vec2(cm,s+2.)),by=.10+.35*h21(vec2(cm,s+3.));for(int i=0;i<9;i++){float f=float(i),u=(f/8.-.5)*2.;vec2 b=vec2(cx+u*g*.62+(h21(vec2(f,cm))-.5)*.08,by+(1.-u*u)*g*(.10+.44*h21(vec2(f*3.1,cm+s))));float r=g*(.10+.20*(1.-u*u)*(.5+.7*h21(vec2(cm,f))));vec2 e=(q-b)/r;float d=length(e)+(fb(Q*9.+f)-.5)*.75;float v=smoothstep(1.,.72,d)*smoothstep(by-.035,by+.045,q.y+(fb(Q*5.)-.5)*.10);if(v>.002){vec3 no=normalize(vec3(e,sqrt(max(.05,1.-dot(e,e)))));float li=clamp(dot(no,normalize(vec3(-.55,.62,.45)))*.62+.42+(fb(Q*14.+f*3.)-.5)*.34,0.,1.)*mix(.62,1.,smoothstep(by,by+g*.42,q.y));l=mix(l,li,v);m=max(m,v);}}}return vec2(m,l);}
void main(){vec3 n=normalize(d);float e=n.y,az=atan(n.x,-n.z);vec3 c=cieloLiso(n);
 // pinceladas del azul
 vec4 t=texture(uTex,vec3(az*1.11408+e*.5,e*2.3,10.));c*=mix(1.,.91+.18*t.a,uTrazo*smoothstep(.02,.2,e));
 float ci=smoothstep(.52,.80,fb(n.xz/(e+.22)*vec2(1.1,3.6)+vec2(uT*.002,2.)))*smoothstep(.12,.4,e)*.42*(1.-uGris);c=mix(c,cNube,ci);
 vec2 a=cumulo(vec2(az*7.6394+uT*.0010,(e-.012)*7.6),48.),b=cumulo(vec2(az*2.8648+uT*.0018,(e-.055)*3.1),18.);
 vec3 sA=mix(cPanza,cNube,smoothstep(.12,.92,a.y)),sB=mix(cPanza,cNube,smoothstep(.15,.85,b.y));float br=(.80+.40*texture(uTex,vec3(az*2.5465-e,e*4.6,10.)).a);sA=mix(sA,cBajo,.34);sB*=mix(1.,br,.7*uTrazo);sB+=cSol*.05*pow(b.y,3.);
 c=mix(c,sA,a.x*.9);c=mix(c,sB,b.x*.97);
 float ds=dot(n,uSol);c+=cSol*smoothstep(.99955,.99985,ds)*3.*(1.-b.x)*(1.-uGris);
 if(uNoche>.4){vec2 g=vec2(az*70.0282,e*70.),i=floor(g);i.x=mod(i.x,440.);c+=smoothstep(.4,1.,uNoche)*step(.972,h21(i))*smoothstep(.13,.04,length(fract(g)-.5))*.9*smoothstep(.03,.25,e)*(1.-b.x)*(1.-a.x);}
 c=mix(c,cAire*mix(.8,1.,smoothstep(.0,.5,e)),uLluvia*mix(.92,.45,smoothstep(.0,.55,e)));if(e<0.)c=mix(mix(cBajo,cAire,.7),vec3(.004,.022,.036)*mix(1.,.25,uNoche),1.-smoothstep(-.30,-.12,e));gl_FragColor=vec4(c,1.);}` });
  const o = new THREE.Mesh(new THREE.SphereGeometry(100, 48, 32), m); o.frustumCulled = false; o.renderOrder = 5; return o;
}
// cada hora, una luz: sol, su color, cielo que ilumina, rebote, cielo alto y bajo, nube y panza, aire, mar hondo, medio y claro
export const HORAS = {
  alba: { sol: [.86, .17, .34], f: 2.7, c: ['#ffc58a', '#93a3cf', '#8d7a72', '#5b7fb4', '#f6d2ae', '#ffe6c6', '#a99bb4', '#d9c4bb', '#0d3040', '#2b707a', '#86bba6'], a: .82 },
  dia: { sol: [.56, .60, -.50], f: 3.0, c: ['#ffebc8', '#8fb4e0', '#a6957a', '#1f64ae', '#a9d0e2', '#fff4df', '#9db4d2', '#a6c6d6', '#063a4a', '#0b6c78', '#3fae9e'], a: 1.02 },
  tarde: { sol: [.80, .28, -.52], f: 3.1, c: ['#ffb266', '#8f8fc4', '#a07258', '#3f5f9e', '#f3b98a', '#ffd9a8', '#a3819f', '#dfae92', '#0c2c42', '#256873', '#7fb39a'], a: .85 },
  noche: { sol: [.45, .55, -.6], f: .62, c: ['#a9c8ff', '#41618f', '#263549', '#0a1a38', '#34557a', '#7e95b4', '#1d2f4c', '#26405e', '#021420', '#0a3244', '#1f5f6c'], a: .62, noche: 1 } };
const MH = { c: HORAS.dia.c.map(() => new THREE.Color()), f: 1, a: 1, noche: 0 };
const GRIS = { c: ['#cfd3cd', '#8c9aa6', '#6e6d68', '#56707f', '#9fb0b4', '#b9c2c2', '#59697a', '#93a3a8', '#062a33', '#1c5458', '#5f988c'], f: 1.25, a: .74 };
// ---- la maqueta: solo se ve nítido lo que está a la distancia de tu personaje; lo de delante y lo del fondo se desenfocan, como en la
// foto de una miniatura. uF: distancia nítida, desenfoque del fondo y de lo de delante (en alturas de pantalla) y ancho de la franja nítida
const COC = `float coc(float z){float d=(z-uF.x)/z;d=sign(d)*max(0.,abs(d)-uF.w);return clamp(d*(d>0.?uF.y/(1.-uF.w):uF.z*1.6),-uF.z,uF.y)*uM;}`;
export function crearRevelado(r, escena, cam) {
  const rt = new THREE.WebGLRenderTarget(4, 4, { type: THREE.HalfFloatType, samples: 4 }); rt.depthTexture = new THREE.DepthTexture(4, 4, THREE.UnsignedIntType); rt.texture.minFilter = rt.texture.magFilter = THREE.LinearFilter;
  const U = { A: { value: rt.texture }, Z: { value: rt.depthTexture }, px: { value: new THREE.Vector2() }, uL: { value: .0 }, uC: { value: 1 }, esc: { value: 1 }, nf: { value: new THREE.Vector2() }, uExp: { value: 1 }, velo: { value: 0 }, D: { value: null }, Br: { value: null }, uBr: { value: 0 }, uG1: { value: new THREE.Vector4() }, uG2: { value: new THREE.Vector4() }, uM: { value: 0 }, uF: { value: new THREE.Vector4(6, .01, .02, .2) }, ...IM };
  const m = new THREE.ShaderMaterial({ uniforms: U, depthTest: false, depthWrite: false, vertexShader: 'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}', fragmentShader: `varying vec2 u;uniform sampler2D A;uniform highp sampler2D Z;uniform vec2 px,nf;uniform float uL,uC,esc,uExp,velo,uM;uniform vec4 uF;uniform sampler2D D,Br;uniform float uBr,uRo;uniform vec4 uG1,uG2,uIm,uIn;${COC}
float az(float n){return fract(sin(n*91.345+uIn.w)*4375.5453);}
float z(vec2 d){float q=texture2D(Z,u+d*px).r*2.-1.;return 2.*nf.x*nf.y/(nf.y+nf.x-q*(nf.y-nf.x));}
vec3 tono(vec3 x){x*=uExp;return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}
void main(){vec3 c=texture2D(A,u).rgb;vec2 gd=u-uIm.xy;float gr=length(gd*vec2(px.y/px.x,1.));
 if(uIm.z>.0005){float m=smoothstep(.30,.85,gr);vec3 s=vec3(0.);float gz=az(dot(floor(u/px),vec2(.0137,.0731)));for(int i=0;i<6;i++)s+=texture2D(A,u-gd*((float(i)+gz)/6.)*uIm.z*m).rgb;c=min(s/6.,vec3(60.));}
 if(uM>.01){vec2 e=px*1.4;vec4 b=(texture2D(D,u)*2.+texture2D(D,u+e)+texture2D(D,u-e)+texture2D(D,u+vec2(e.x,-e.y))+texture2D(D,u+vec2(-e.x,e.y)))/6.;float k=max(smoothstep(.8,2.6,abs(coc(z(vec2(0.))))/px.y),b.a);c=mix(c,b.rgb,k);}if(uBr>.001)c=c*(1.-uBr*.6)+texture2D(Br,u).rgb*uBr;c=tono(c*.72);if(uG2.w>0.){float y=dot(c,vec3(.3,.59,.11));c*=mix(vec3(uG1.w,uG2.xy),uG1.rgb,smoothstep(.04,.42,y));c=mix(vec3(dot(c,vec3(.3,.59,.11))),c,uG2.z);c=clamp(c,0.,1.);c=mix(c,c*c*(3.-2.*c),uG2.w);}float l=dot(c,vec3(.3,.59,.11));c=mix(vec3(l),c,(1.02+.09*uM)*uC);c=mix(c,c*c*(3.-2.*c),.18+.08*uM);
 if(uL>.001){float g=esc*1.1,a=z(vec2(0.)),s=0.;s+=max(0.,z(vec2(g,0.))+z(vec2(-g,0.))-2.*a);s+=max(0.,z(vec2(0.,g))+z(vec2(0.,-g))-2.*a);float k=smoothstep(.05,.11,s/a)*(1.-smoothstep(40.,260.,a));c=mix(c,c*vec3(.24,.18,.20),k*uL);}
 if(uIn.x>.001){float y=dot(c,vec3(.3,.59,.11));c=mix(c,mix(vec3(y),c,.22)*vec3(.30,.36,.48),uIn.x*smoothstep(.10,.42,gr));}
 if(uRo>.001){vec2 b=abs(u-.5)*2.;c=mix(c,vec3(.42,.02,.01),.8*uRo*smoothstep(.55,1.15,max(b.x,b.y)*.55+length(b)*.45));}
 c=pow(max(c,0.),vec3(1./2.2));vec2 q=u-.5;c*=1.-.22*dot(q,q)*1.4;c=mix(c,vec3(.03,.06,.09),velo);gl_FragColor=vec4(c,1.);}` });
  const rb = [0, 1].map(() => new THREE.WebGLRenderTarget(4, 4, { type: THREE.HalfFloatType, depthBuffer: false })), VS = 'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}', CAB = `varying vec2 u;uniform sampler2D A;uniform highp sampler2D Z;uniform vec2 px,nf;uniform float uM;uniform vec4 uF;${COC}`, uB = { ...U, B: { value: rb[0].texture } };
  const mB = new THREE.ShaderMaterial({ uniforms: U, depthTest: false, depthWrite: false, vertexShader: VS, fragmentShader: CAB + `void main(){vec3 c=vec3(0.);float k=0.,w=0.;for(int i=0;i<4;i++){vec2 o=(vec2(i&1,i>>1)*2.-1.)*px*.75;float q=texture2D(Z,u+o).r*2.-1.,z=2.*nf.x*nf.y/(nf.y+nf.x-q*(nf.y-nf.x)),a=coc(z),p=1.+4.*abs(a)/.02;c+=min(texture2D(A,u+o).rgb,vec3(5.))*p;k+=a*p;w+=p;}gl_FragColor=vec4(c/w,k/w);}` });
  const mC = new THREE.ShaderMaterial({ uniforms: uB, defines: { N: 28 }, depthTest: false, depthWrite: false, vertexShader: VS, fragmentShader: CAB + `uniform sampler2D B;void main(){vec4 c=texture2D(B,u);float asp=px.x/px.y,R=max(uF.y,uF.z)*uM,cc=max(c.a,0.),W=1.,de=0.;vec3 S=c.rgb;
 for(int i=0;i<N;i++){float f=(float(i)+.5)/float(N),r=sqrt(f)*R,a=float(i)*2.39996;vec4 s=texture2D(B,u+vec2(cos(a)*asp,sin(a))*r);
  // lo del fondo no mancha lo que está nítido delante; lo de delante sí se derrama sobre lo de detrás
  float q=s.a<0.?-s.a:min(s.a,max(cc,-c.a)),w=smoothstep(r-px.y*2.,r+px.y*2.,q+px.y);S+=s.rgb*w;W+=w;if(s.a<0.)de+=w*smoothstep(px.y,px.y*4.,-s.a);}
 gl_FragColor=vec4(S/W,clamp(de/float(N)*2.6,0.,1.));}` });
  const q = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), m), s2 = new THREE.Scene(), c2 = new THREE.Camera(); q.frustumCulled = false; s2.add(q);
  const C = ['cSol', 'cCielo', 'cRebote', 'cAlto', 'cBajo', 'cNube', 'cPanza', 'cAire', 'cHondo', 'cMedio', 'cClaro'], a = new THREE.Color(), b = new THREE.Color(); let H = HORAS.dia;
  U.D.value = rb[1].texture; return { U, rt, tri: 0, aire: null, caldeo: null, conAire: true, grado: false, menudo() { mC.defines.N = 14; mC.needsUpdate = true; }, muestras(n) { rt.samples = n; rt.dispose(); },
    poner(h) { H = HORAS[h]; PU.uSol.value.set(...H.sol).normalize(); PU.uNoche.value = H.noche || 0; this.nublar(PU.uGris.value); this.aire?.poner(h); },
    // de una luz a otra (luzDe, en dia.js): el día que avanza igual para todos
    mezcla(l) { const A = HORAS[l.de], B = HORAS[l.a], k = l.k, m = (x, y) => x + (y - x) * k; MH.f = m(A.f, B.f) * l.baja; MH.a = m(A.a, B.a); MH.noche = m(A.noche || 0, B.noche || 0); MH.c.forEach((q, i) => { q.set(A.c[i]); b.set(B.c[i]); q.lerp(b, k); }); H = MH; PU.uSol.value.set(...l.sol).normalize(); PU.uNoche.value = MH.noche; this.nublar(PU.uGris.value); this.aire?.mezcla(l); },
    nublar(k) { PU.uGris.value = k; const n = 1 - .7 * (H.noche || 0); C.forEach((q, i) => { a.set(H.c[i]); b.set(GRIS.c[i]); const v = PU[q].value.copy(a).lerp(b, k * n * .92); const f = i === 0 ? H.f + (GRIS.f * n - H.f) * k : i === 1 ? H.a + (GRIS.a - H.a) * k * n : i === 2 ? (H.a + (GRIS.a - H.a) * k * n) * .62 : 1; v.multiplyScalar(f); }); },
    tam(w, h, p) { rt.setSize(Math.round(w * p), Math.round(h * p)); for (const b of rb) b.setSize(Math.ceil(w * p / 2), Math.ceil(h * p / 2)); if (this.conAire) this.aire?.tam(rt.width, rt.height); U.px.value.set(1 / rt.width, 1 / rt.height); U.esc.value = Math.max(1, p * Math.min(1.3, Math.max(.7, Math.min(w, h) / 800))); },
    dibuja(t) { PU.uT.value = t % 3600; cam.updateMatrixWorld(); PU.uCam.value.setFromMatrixPosition(cam.matrixWorld); U.nf.value.set(cam.near, cam.far); r.setRenderTarget(rt); r.setClearColor(0, 1); r.clear(); this.caldeo?.mira(); r.render(escena, cam); this.tri = r.info.render.triangles; this.lla = r.info.render.calls; U.A.value = rt.texture; U.uBr.value = U.uG2.value.w = 0; if (this.aire && !this.conAire && this.grado) { const g = this.aire.g; U.uG1.value.set(g[0], g[1], g[2], g[3]); U.uG2.value.set(g[4], g[5], g[6], g[7]); } if (this.aire && this.conAire && this.aire.listo()) { this.aire.dibuja(); U.A.value = this.aire.salida; U.Br.value = this.aire.brillo; U.uBr.value = this.aire.b; if (this.aire.color > 0) { const g = this.aire.g; U.uG1.value.set(g[0], g[1], g[2], g[3]); U.uG2.value.set(g[4], g[5], g[6], g[7]); } } if (U.uM.value > .01) { q.material = mB; r.setRenderTarget(rb[0]); r.render(s2, c2); q.material = mC; r.setRenderTarget(rb[1]); r.render(s2, c2); q.material = m; } r.setRenderTarget(null); r.render(s2, c2); } };
}
// lejos del origen a los float les faltan decimales: el dibujo se calcula desde un punto cercano a la cámara, que salta de kilómetro en kilómetro (las baldosas encajan: no se nota)
export function origen(x, z) { const a = Math.round(x / 1000) * 1000, b = Math.round(z / 1000) * 1000, m = (v, p) => ((v % p) + p) % p; PU.uOr.value.set(a, b); PU.uWo.value.set(m(.853 * a - .523 * b, 2000), m(.523 * a + .853 * b, 10000)); }
export async function cargarTrazos(r, rgb, rel, lado = 512, n = 12) {
  const lee = async b => { const i = await createImageBitmap(new Blob([b], { type: 'image/webp' }), { colorSpaceConversion: 'none', premultiplyAlpha: 'none' }), c = document.createElement('canvas'); c.width = i.width; c.height = i.height; const x = c.getContext('2d', { willReadFrequently: true }); x.drawImage(i, 0, 0); return x.getImageData(0, 0, i.width, i.height).data; };
  const [a, b] = [await lee(rgb), await lee(rel)], d = new Uint8Array(lado * lado * n * 4); for (let i = 0; i < d.length; i += 4) { d[i] = a[i]; d[i + 1] = a[i + 1]; d[i + 2] = a[i + 2]; d[i + 3] = b[i]; }
  const t = new THREE.DataArrayTexture(d, lado, lado, n); t.format = THREE.RGBAFormat; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.minFilter = THREE.LinearMipmapLinearFilter; t.magFilter = THREE.LinearFilter; t.generateMipmaps = true; t.anisotropy = Math.min(8, r.capabilities.getMaxAnisotropy()); t.needsUpdate = true; PU.uTex.value = t; return t;
}
// la obra del barco: dos series de doce capas. Color y hueco en una; relieve, rugosidad y pintura en la otra
export async function cargarObra(r, c, n, m, k = 12) {
  const lee = async b => { if (Array.isArray(b)) { const l = []; for (const q of b) l.push(await lee(q)); const d = new Uint8ClampedArray(l.reduce((n, q) => n + q.data.length, 0)); let o = 0; for (const q of l) { d.set(q.data, o); o += q.data.length; } return { data: d, width: l[0].width }; } const i = await createImageBitmap(new Blob([b], { type: 'image/webp' }), { colorSpaceConversion: 'none', premultiplyAlpha: 'none' }), q = document.createElement('canvas'); q.width = i.width; q.height = i.height; const x = q.getContext('2d', { willReadFrequently: true }); x.drawImage(i, 0, 0); return x.getImageData(0, 0, i.width, i.height); };
  const A = await lee(c), B = await lee(n), C = await lee(m), l = A.width; for (let i = 0; i < A.data.length; i += 4) { A.data[i + 3] = C.data[i + 1]; B.data[i + 3] = C.data[i]; }
  [['uObC', A], ['uObN', B]].forEach(([u, q]) => { const t = new THREE.DataArrayTexture(new Uint8Array(q.data.buffer), l, l, k); t.format = THREE.RGBAFormat; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.minFilter = THREE.LinearMipmapLinearFilter; t.magFilter = THREE.LinearFilter; t.generateMipmaps = true; t.anisotropy = Math.min(8, r.capabilities.getMaxAnisotropy()); t.needsUpdate = true; PU[u].value = t; });
}

