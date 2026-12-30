// Gente andando por la taberna con el MISMO choque que el juego (círculo contra cajas giradas). Mide atascos.
export function azar(s){return()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
const lim=(x,a,b)=>Math.min(b,Math.max(a,x));
export function mundo(cho,y0=0,caja=[-7,-9,7.2,4.2],q=.06,vale=null){ // choques de una planta
 const C=cho.filter(c=>!(c[6]<y0+.28||c[5]>y0+1.5)).map(c=>({x:c[0],z:c[1],u:c[2],w:c[3],co:Math.cos(c[4]),si:Math.sin(c[4])}));
 const dist=(x,z)=>{let m=9;for(const c of C){const dx=x-c.x,dz=z-c.z,u=dx*c.co-dz*c.si,w=dx*c.si+dz*c.co,a=Math.abs(u)-c.u,b=Math.abs(w)-c.w,d=a>0||b>0?Math.hypot(Math.max(a,0),Math.max(b,0)):Math.max(a,b);if(d<m)m=d}return m};
 const empuja=(p,R)=>{for(let n=0;n<3;n++)for(const c of C){const dx=p.x-c.x,dz=p.z-c.z;if(Math.abs(dx)>c.u+c.w+R&&Math.abs(dz)>c.u+c.w+R)continue;const u=dx*c.co-dz*c.si,w=dx*c.si+dz*c.co,cu=lim(u,-c.u,c.u),cw=lim(w,-c.w,c.w);let a=u-cu,b=w-cw,d=Math.hypot(a,b);if(d>=R)continue;if(d<1e-5){const pu=c.u-Math.abs(u),pw=c.w-Math.abs(w);if(pu<pw){a=Math.sign(u)||1;b=0;d=-pu}else{a=0;b=Math.sign(w)||1;d=-pw}}else{a/=d;b/=d}const f=R-d;p.x+=a*f*c.co+b*f*c.si;p.z+=-a*f*c.si+b*f*c.co}};
 const[x0,z0,x1,z1]=caja,W=Math.round((x1-x0)/q),H=Math.round((z1-z0)/q),D=new Float32Array(W*H);D.fill(1.6);
 // distancia de cada celda al choque más cercano (hasta 1,6 m), choque a choque
 for(const c of C){const R=Math.hypot(c.u,c.w)+1.6,i0=lim(Math.floor((c.x-R-x0)/q),0,W-1),i1=lim(Math.ceil((c.x+R-x0)/q),0,W-1),j0=lim(Math.floor((c.z-R-z0)/q),0,H-1),j1=lim(Math.ceil((c.z+R-z0)/q),0,H-1);for(let j=j0;j<=j1;j++)for(let i=i0;i<=i1;i++){const dx=x0+(i+.5)*q-c.x,dz=z0+(j+.5)*q-c.z,a=Math.abs(dx*c.co-dz*c.si)-c.u,b=Math.abs(dx*c.si+dz*c.co)-c.w,d=a>0||b>0?Math.hypot(Math.max(a,0),Math.max(b,0)):Math.max(a,b),k=j*W+i;if(d<D[k])D[k]=d}}
 if(vale)for(let j=0;j<H;j++)for(let i=0;i<W;i++)if(!vale(x0+(i+.5)*q,z0+(j+.5)*q))D[j*W+i]=-1;
 const cel=(x,z)=>[lim(Math.floor((x-x0)/q),0,W-1),lim(Math.floor((z-z0)/q),0,H-1)],pt=k=>[x0+(k%W+.5)*q,z0+(Math.floor(k/W)+.5)*q];
 const campos=new Map();
 function campo(x,z,R){ // distancias al destino por el suelo libre (Dijkstra); prefiere no rozar
  const id=[x.toFixed(2),z.toFixed(2),R]+'';if(campos.has(id))return campos.get(id);const F=new Float32Array(W*H).fill(1e9),[i,j]=cel(x,z);let k0=j*W+i;if(D[k0]<R){let b=1e9;for(let k=0;k<W*H;k++)if(D[k]>=R){const[a,c]=pt(k),e=Math.hypot(a-x,c-z);if(e<b){b=e;k0=k}}}
  F[k0]=0;const cub=[[k0]];for(let n=0;n<cub.length;n++)for(const k of cub[n]||[]){if(Math.floor(F[k]/q)!==n)continue;const a=k%W,b=(k-a)/W;for(let dj=-1;dj<2;dj++)for(let di=-1;di<2;di++){if(!di&&!dj)continue;const c=a+di,e=b+dj;if(c<0||e<0||c>=W||e>=H)continue;const h=e*W+c;if(D[h]<R)continue;const f=F[k]+q*(di&&dj?1.414:1)*(1+Math.max(0,R+.12-D[h])*3);if(f<F[h]-1e-6){F[h]=f;(cub[Math.floor(f/q)]??=[]).push(h)}}}
  campos.set(id,F);return F}
 function rumbo(p,F){const[i,j]=cel(p.x,p.z);let b=1e9,bi=i,bj=j;for(let dj=-3;dj<=3;dj++)for(let di=-3;di<=3;di++){const c=i+di,e=j+dj;if(c<0||e<0||c>=W||e>=H)continue;const f=F[e*W+c]+Math.hypot(di,dj)*q*.6;if(f<b){b=f;bi=c;bj=e}}const[x,z]=pt(bj*W+bi);const l=Math.hypot(x-p.x,z-p.z)||1;return[(x-p.x)/l,(z-p.z)/l]}
 return{C,dist,empuja,campo,rumbo,D,W,H,q,x0,z0,cel,pt}}
/** o: {n jugadores, npc, parados, R radio con muebles, P radio entre personas, modo:'duro'|'blando'|'nada', seg, semilla, sitios, puestos} */
export function simula(M,o){
 const r=azar(o.semilla??1),A=[],dt=1/30,S=o.sitios,V=1.48;const el=l=>l[Math.floor(r()*l.length)];
 for(const p of o.parados||[])A.push({x:p[0],z:p[1],x0:p[0],z0:p[1],fijo:1,tipo:'parado'});
 for(const t of o.npc||[])A.push({x:t[0][0],z:t[0][1],ruta:t,i:0,tipo:'npc',esp:r()*2,R:o.R});
 for(let k=0;k<o.n;k++){const s=el(S);A.push({x:s[0]+(r()-.5)*.3,z:s[1]+(r()-.5)*.3,tipo:'jug',esp:r()*3,R:o.R})}
 const nuevo=a=>{const d=a.ruta?a.ruta[a.i=(a.i+1)%a.ruta.length]:el(S);a.d=d;a.F=M.campo(d[0],d[1],o.R);const[i,j]=M.cel(a.x,a.z);a.id=1e9;for(let e=-5;e<6;e++)for(let c=-5;c<6;c++){const h=lim(j+e,0,M.H-1)*M.W+lim(i+c,0,M.W-1);a.id=Math.min(a.id,a.F[h]+Math.hypot(e,c)*M.q)};a.t=0;a.at=0;a.tr=0;a.ult=[a.x,a.z];a.tu=0};
 const R_={viajes:0,ideal:0,real:0,trab:0,and:0,at1:0,at3:0,at8:0,sola:0,pares:0,sinpaso:0,mapa:new Float32Array(M.W*M.H),max:0};
 for(let t=0;t<o.seg;t+=dt){
  for(const a of A){a.px=a.x;a.pz=a.z;if(a.fijo)continue;if(a.esp>0){a.esp-=dt;a.vx=a.vz=0;if(a.esp<=0)nuevo(a);continue}
   if(!a.d){nuevo(a)}
   let[u,w]=M.rumbo(a,a.F);if(o.mano&&a.tipo=='jug'){a.tm=(a.tm??0)-dt;if(a.tm<=0){a.tm=.2+.12*r();const g=Math.round((Math.atan2(u,w)+(r()-.5)*.5)/(Math.PI/8))*Math.PI/8;a.u=Math.sin(g);a.w=Math.cos(g)}u=a.u;w=a.w}const n=a.tipo=='jug'?.12*Math.sin(t*1.7+a.x0??0):0;a.vx=u*V;a.vz=w*V;a.x+=a.vx*dt;a.z+=a.vz*dt}
  // entre personas
  if(o.modo!='nada')for(let i=0;i<A.length;i++)for(let j=i+1;j<A.length;j++){const a=A[i],b=A[j];let dx=b.x-a.x,dz=b.z-a.z,d=Math.hypot(dx,dz);const Q=2*o.P;if(d>=Q)continue;if(d<1e-4){dx=r()-.5;dz=r()-.5;d=Math.hypot(dx,dz)}dx/=d;dz/=d;const ma=a.vx||a.vz,mb=b.vx||b.vz;let f=Q-d,ka,kb;
    if(o.modo=='duro'){ka=a.fijo||!ma&&mb?0:b.fijo||!mb&&ma?1:.5;kb=ka==.5?.5:1-ka;if(!ma&&!mb)ka=kb=.5}
    else{f=Math.min(f*f/Q*.9*30*dt*(o.fz??1),(o.tope??.5)*V*dt);ka=!ma&&mb?.35:!mb&&ma?.65:.5;kb=1-ka;if(a.fijo){kb=1;ka=0}if(b.fijo){ka=1;kb=0}
      // se aparta de lado: el que anda rodea por su derecha
      if(ma){a.x+=-dz*f*ka*.8*(1);a.z+=dx*f*ka*.8}if(mb){b.x-=-dz*f*kb*.8;b.z-=dx*f*kb*.8}}
    a.x-=dx*f*ka;a.z-=dz*f*ka;b.x+=dx*f*kb;b.z+=dz*f*kb}
  for(const a of A){if(a.fijo)continue;M.empuja(a,o.R);if(a.esp>0)continue;R_.and+=dt;a.t+=dt;a.tu+=dt;
   if(a.tu>=.5){const v=Math.hypot(a.x-a.ult[0],a.z-a.ult[1])/a.tu;a.ult=[a.x,a.z];a.tu=0;const quieto=v<.3*V;if(quieto){a.at+=.5;R_.trab+=.5;const[i,j]=M.cel(a.x,a.z);R_.mapa[j*M.W+i]+=.5;if(a.at==1)R_.at1++;if(a.at==3)R_.at3++;if(a.at==8)R_.at8++;R_.max=Math.max(R_.max,a.at)}else a.at=0}
   const l=Math.hypot(a.x-a.d[0],a.z-a.d[1]),[i,j]=M.cel(a.x,a.z);if(l<(a.ruta?.35:.55)||a.F[j*M.W+i]<.35){R_.viajes++;R_.ideal+=a.id/V;R_.real+=a.t;a.d=null;a.esp=a.ruta?1.5+r()*2:1+r()*5}
   else if(a.t>60){R_.sinpaso++;a.d=null;a.esp=1;const s=el(S);a.x=s[0];a.z=s[1]}}
  for(let i=0;i<A.length;i++)for(let j=i+1;j<A.length;j++){R_.pares+=dt;if(Math.hypot(A[i].x-A[j].x,A[i].z-A[j].z)<.24)R_.sola+=dt}
  if(o.foto)o.foto(t,A)}
 R_.pers=A.length;return R_}
