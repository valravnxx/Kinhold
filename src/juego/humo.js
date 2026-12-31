// Kinhold 2 — humo de chimeneas: bocanadas que suben, se las lleva el viento, se ensanchan y se deshacen. Se mueven enteras en la tarjeta gráfica.
import * as THREE from 'three'; import { PU, GLSL } from './pintura.js'; import { AJ } from './aire.js';
export function crearHumo(padre, bocas, { n = 36, fino = 1 } = {}) {   // bocas: [x, y, z, ancho]
  const g = new THREE.InstancedBufferGeometry(), N = bocas.length * n, B = new Float32Array(N * 4), F = new Float32Array(N * 3); g.setAttribute('position', new THREE.BufferAttribute(new Float32Array([-1, -1, 0, 1, -1, 0, 1, 1, 0, -1, 1, 0]), 3)); g.setIndex([0, 1, 2, 0, 2, 3]);
  for (let i = 0; i < N; i++) { const b = bocas[i / n | 0]; B.set(b, i * 4); F.set([(i % n + Math.random() * .3) / n, Math.random(), i / n | 0], i * 3); } g.setAttribute('boca', new THREE.InstancedBufferAttribute(B, 4)); g.setAttribute('fas', new THREE.InstancedBufferAttribute(F, 3)); g.instanceCount = N;
  const fu = Array.from({ length: 12 }, () => 0), u = { ...PU, uFu: { value: fu }, uVi: { value: new THREE.Vector3() }, uEs: { value: fino }, uTh: { value: 0 } };
  const m = new THREE.ShaderMaterial({ uniforms: u, transparent: true, depthWrite: false, side: THREE.DoubleSide, vertexShader: `attribute vec4 boca;attribute vec3 fas;uniform float uFu[12],uEs,uTh;uniform vec3 uVi;varying vec2 q;varying float al,ed,se;varying vec3 vW;
void main(){q=position.xy;float vida=mix(9.,13.,fas.y)*mix(.55,1.,uEs),e=fract(uTh/vida+fas.x),t=e*vida;se=fas.y*17.+fas.x*31.;ed=e;float w=boca.w*(.75+.5*fas.y);
 // sube con fuerza y va perdiendo empuje; el viento la coge poco a poco
 float s=1.-exp(-t*.42);vec3 o=vec3(0.,s*3.0*uEs+t*.30*uEs,0.)+uVi*(t-1.6*(1.-exp(-t/1.6)));o.x+=sin(uTh*.7+fas.y*30.+t*.8)*.10*t*.35*uEs;o.z+=cos(uTh*.6+fas.y*50.+t*.7)*.10*t*.35*uEs;
 float r=w*(1.05+t*.44);al=uFu[int(fas.z+.5)]*smoothstep(0.,.05,e)*pow(1.-e,1.4);vec4 v=modelViewMatrix*vec4(boca.xyz,1.);v.xyz+=mat3(viewMatrix)*o;float an=fas.y*6.28+t*(fas.x-.5)*.5;v.xy+=mat2(cos(an),sin(an),-sin(an),cos(an))*position.xy*r;q=position.xy;vW=(inverse(viewMatrix)*v).xyz;if(al<.004)v.xyz=vec3(0.,0.,9.);gl_Position=projectionMatrix*v;}`,
    fragmentShader: `varying vec2 q;varying float al,ed,se;varying vec3 vW;${GLSL}
void main(){float r=length(q);if(r>1.)discard;float a=vn(q*1.7+se)*.55+vn(q*3.9+se*2.+uT*.12)*.30+vn(q*8.3-se)*.15;float d=smoothstep(1.,.15,r+(a-.5)*.8)*smoothstep(1.,.86,r);d*=mix(1.,smoothstep(.30,.72,a),smoothstep(.15,.9,ed));
 vec3 V=normalize(cameraPosition-vW),R=normalize(cross(vec3(0.,1.,0.),V)),U=cross(V,R),n=normalize(R*q.x+U*q.y+V*sqrt(max(.05,1.-r*r))+(a-.5)*.8);float l=clamp(dot(n,uSol)*.5+.5,0.,1.),tr=pow(max(dot(-V,uSol),0.),4.);
 vec3 c=vec3(.50,.50,.51)*(cSol*(l*l*.55+tr*.5*(1.-ed))+mix(cRebote,cCielo,n.y*.5+.5)*.72);float D=distance(cameraPosition,vW);c=aire(c,D,-V);gl_FragColor=vec4(c,min(d*al*1.5,.9)*smoothstep(1.2,4.,D));}` });
  const o = new THREE.Mesh(g, m); o.frustumCulled = false; o.renderOrder = 7; padre.add(o);
  return { o, fu, cuadro(h, viento, vx = 0, vz = 0) { o.visible = AJ.humo > 0 && fu.some(f => f > .01); u.uTh.value = h % 5400; const v = Math.min(1.1, .10 * viento.v); u.uVi.value.set(Math.sin(viento.dir) * v + vx, 0, Math.cos(viento.dir) * v + vz); } };
}
// cuánto humea cada casa según la hora
const FU = { herreria: [.55, .85, .7, .12], tahona: [.9, .6, .45, .3], taberna: [.35, .5, .75, .6], casa: [.6, .22, .5, .22] };
export const cuanto = (c, hora) => (FU[c] || FU.casa)[{ alba: 0, dia: 1, tarde: 2, noche: 3 }[hora] ?? 1];
