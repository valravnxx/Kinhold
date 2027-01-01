// Vida en la cara del marinero: parpadeo, mirada que salta de un sitio a otro, ojos que van por delante de la cabeza y, si se quiere, mirar a algo.
// import {vida} from './vida.js'; const v=vida(modelo);  en cada imagen, DESPUÉS de mixer.update(dt):  v.paso(dt)
// v.mira(punto)  mira a un THREE.Vector3 del mundo (se puede mover); v.mira(null) lo suelta. Huesos: ojo_l, ojo_r, parpado_l, parpado_r (el ángulo de cierre, en userData.cierra)
import * as THREE from 'three';
const G=Math.PI/180,lim=(x,a,b)=>Math.min(b,Math.max(a,x));
export function vida(M,azar=Math.random){
 const N=n=>M.getObjectByName(n),ca=N('Head'),cu=N('neck'),oj=[N('ojo_l'),N('ojo_r')],pa=[N('parpado_l'),N('parpado_r')];if(!ca||oj.includes(undefined))return{paso(){},mira(){}};
 const entre=(a,b)=>a+(b-a)*azar(),q=new THREE.Quaternion(),q2=new THREE.Quaternion(),e=new THREE.Euler(),d=new THREE.Vector3(),o=new THREE.Vector3();
 let tp=entre(1,3),fp=-1,doble=false,ts=.4,ax=0,ay=0,x=0,y=0,y0=null,x0=0,vy=0,vx=0,punto=null,peso=0,hx=0,hy=0;
 const espera=()=>{const u=azar();return u<.2?entre(1.2,2.4):u<.85?entre(2.4,5.2):entre(5.2,8)};
 const parpadea=()=>{if(fp<0){fp=0;doble=azar()<.125}};
 // un dato malo en un solo cuadro (un sitio o un punto que no es un número) se quedaba aquí para siempre, y la persona sin cabeza (valravnx, 1 ene 2027)
 const vale=p=>p&&Number.isFinite(p.x+p.y+p.z);
 function paso(dt){if(!(dt>0))return;if(!Number.isFinite(hx+hy+x+y+vx+vy+peso+x0+(y0||0))){hx=hy=x=y=vx=vy=peso=x0=0;y0=null}if(!vale(punto))punto=null;
  M.updateWorldMatrix(true,true);
  // hacia dónde lleva la cabeza la animación, respecto al cuerpo
  q.copy(M.getWorldQuaternion(q)).invert().multiply(ca.getWorldQuaternion(q2));e.setFromQuaternion(q,'YXZ');
  if(y0===null){y0=e.y;x0=e.x}const k=1-Math.exp(-dt*14);let w=(e.y-y0)/dt;if(Math.abs(w)>20)w=0;vy+=(w-vy)*k;w=(e.x-x0)/dt;if(Math.abs(w)>20)w=0;vx+=(w-vx)*k;y0=e.y;x0=e.x;
  // sitio en que fija la vista: saltos cortos casi siempre
  ts-=dt;if(ts<=0){const g=azar()<.75?entre(1.5,6):entre(6,15),a=entre(0,2*Math.PI);ay=Math.cos(a)*g*G;ax=Math.sin(a)*g*.45*G+1.5*G;ts=azar()<.3?entre(.25,.7):entre(.7,2.8);if(g>10&&azar()<.5)parpadea()}
  let my=ay+lim(vy*.17,-15*G,15*G),mx=ax+lim(vx*.12,-8*G,8*G);
  // mirar a algo: los ojos llegan antes y la cabeza pone el resto
  peso+=((punto?1:0)-peso)*(1-Math.exp(-dt*5));
  if(punto||peso>.01){if(punto){ca.getWorldPosition(o);d.copy(punto).sub(o);d.y-=.08;d.applyQuaternion(M.getWorldQuaternion(q).invert());const ty=Math.atan2(d.x,d.z),tx=-Math.atan2(d.y,Math.hypot(d.x,d.z)),al=Math.abs(ty)<100*G?1:0,r=1-Math.exp(-dt*4.5);
    hy+=(lim((ty-e.y)*.8,-55*G,55*G)*al-hy)*r;hx+=(lim((tx-e.x)*.7,-25*G,25*G)*al-hx)*r;const oy=al?ty-e.y-hy*peso:0,ox=al?tx-e.x-hx*peso:0;my=my*(1-peso)+(oy+ay*.25)*peso;mx=mx*(1-peso)+(ox+ax*.25)*peso}
   // giro de la cabeza en el marco del cuerpo
   q.copy(M.getWorldQuaternion(q));q2.setFromEuler(e.set(hx*peso,hy*peso,0,'YXZ'));const iq=q.clone().invert();
   // como una persona: el cuello pone parte del giro y la cabeza el resto
   const gira=(h,r)=>{const pw=h.parent.getWorldQuaternion(new THREE.Quaternion()),cw=h.getWorldQuaternion(new THREE.Quaternion());h.quaternion.copy(pw.invert().multiply(q.clone().multiply(r).multiply(iq)).multiply(cw))};
   if(cu){const r=new THREE.Quaternion().slerp(q2,.4);gira(cu,r);gira(ca,r.invert().multiply(q2))}else gira(ca,q2)}
  const s=1-Math.exp(-dt*38);y+=(lim(my,-24*G,24*G)-y)*s;x+=(lim(mx,-14*G,16*G)-x)*s;for(const b of oj)b.rotation.set(x,y,0);
  // parpadeo: baja en 0,07 s, se queda 0,04 y sube más despacio
  tp-=dt;if(tp<=0){parpadea();tp=espera()}let c=0;if(fp>=0){fp+=dt;c=fp<.07?fp/.07:fp<.11?1:fp<.27?1-(fp-.11)/.16:0;c=c*c*(3-2*c);if(fp>=.27){fp=-1;if(doble){doble=false;tp=entre(.12,.3)}}}
  const ab=.13+lim(x/(16*G),-.7,1)*.20;for(const p of pa){const a=ab+(p.userData.cae||0);p.rotation.x=(a+(1.02-a)*c)*p.userData.cierra*G}}
 return{paso,mira:p=>{punto=p},parpadea}}
