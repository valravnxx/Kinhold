// node hojas.mjs <c_plantas.glb> <hojas.glb> <resto.glb> <parte de las altas> <parte de las bajas> <cuánto crecen>
// Aligerar las plantas sin dejarlas peladas. Una hoja es una pieza suelta de 12 a 50 triángulos: el aligerado normal las borra enteras. Aquí cada hoja pequeña pasa a ser
// un rombo por las dos caras, con su sitio, su dirección y su color; si sobran, se quita una parte y las demás crecen. Lo grande (troncos, palmas, pencas) va aparte, al aligerado normal
import {NodeIO,Document} from '@gltf-transform/core';const io=new NodeIO(),[,,en,sh,sr,ka,kb,cr]=process.argv,KA=+ka,KB=+kb,CR=+cr,d=await io.read(en);
const H=new Document(),R=new Document(),bh=H.createBuffer(),br=R.createBuffer(),eh=H.createScene(),er=R.createScene(),mh={},mr={};let nh=0,nr=0,hubo=0;
const pon=(D,bu,mm,me,mat,q)=>{const A=(t,a)=>D.createAccessor().setType(t).setArray(a).setBuffer(bu);me.addPrimitive(D.createPrimitive().setMaterial(mm[mat]??=D.createMaterial(mat)).setIndices(A('SCALAR',new Uint32Array(q.I))).setAttribute('POSITION',A('VEC3',new Float32Array(q.P))).setAttribute('NORMAL',A('VEC3',new Float32Array(q.N))).setAttribute('TEXCOORD_0',A('VEC2',new Float32Array(q.U))).setAttribute('COLOR_0',A('VEC4',new Uint8Array(q.C)).setNormalized(true)))};
const nz=v=>{const l=Math.hypot(...v)||1;return v.map(x=>x/l)},X=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],azar=n=>{const v=Math.sin(n*12.9898)*43758.5453;return v-Math.floor(v)};
for(const n of d.getRoot().listNodes()){const m=n.getMesh();if(!m)continue;const mH=H.createMesh(n.getName()),mR=R.createMesh(n.getName());let ah=0,ar=0;
 for(const p of m.listPrimitives()){const mat=p.getMaterial().getName(),P=p.getAttribute('POSITION').getArray(),N=p.getAttribute('NORMAL').getArray(),U=p.getAttribute('TEXCOORD_0').getArray(),Ca=p.getAttribute('COLOR_0'),C=Ca.getArray(),I=p.getIndices().getArray();
  const q={P:[],N:[],U:[],C:[],I:[],m:new Map()},z={P:[],N:[],U:[],C:[],I:[]},copia=t=>{for(let e=0;e<3;e++){const i=I[t+e];let k=q.m.get(i);if(k===undefined){k=q.P.length/3;q.m.set(i,k);for(let c=0;c<3;c++){q.P.push(P[i*3+c]);q.N.push(N[i*3+c])}q.U.push(U[i*2],U[i*2+1]);for(let c=0;c<4;c++)q.C.push(C[i*4+c])}q.I.push(k)}};
  if(mat!=='hoja'){for(let t=0;t<I.length;t+=3)copia(t)}
  else{const nv=P.length/3,pa=new Int32Array(nv),key=new Map(),rep=new Int32Array(nv);for(let i=0;i<nv;i++){const k=P[i*3].toFixed(3)+P[i*3+1].toFixed(3)+P[i*3+2].toFixed(3),r=key.get(k);if(r===undefined){key.set(k,i);rep[i]=i}else rep[i]=r;pa[i]=i}
   const f=i=>{while(pa[i]!==i){pa[i]=pa[pa[i]];i=pa[i]}return i};for(let t=0;t<I.length;t+=3){const a=f(rep[I[t]]);let b=f(rep[I[t+1]]);pa[a]=b;b=f(b);pa[f(rep[I[t+2]])]=b}
   const B=new Map();for(let t=0;t<I.length;t+=3){const r=f(rep[I[t]]);let b=B.get(r);if(!b)B.set(r,b={t:[],v:new Set()});b.t.push(t);for(let e=0;e<3;e++)b.v.add(I[t+e])}
   for(const b of B.values()){const V=[...b.v];let c=[0,0,0];for(const i of V)for(let k=0;k<3;k++)c[k]+=P[i*3+k]/V.length;
    // la punta: lo más lejos del centro; la otra, lo más lejos de la primera; los lados, lo más ancho de través
    let A=0,D=-1;for(const i of V){const e=Math.hypot(P[i*3]-c[0],P[i*3+1]-c[1],P[i*3+2]-c[2]);if(e>D){D=e;A=i}}let Z=0;D=-1;for(const i of V){const e=Math.hypot(P[i*3]-P[A*3],P[i*3+1]-P[A*3+1],P[i*3+2]-P[A*3+2]);if(e>D){D=e;Z=i}}
    if(b.t.length>100||D>1.02){b.t.forEach(copia);continue}hubo++;const alta=c[1]>2;if(azar(hubo)>(alta?KA:KB))continue;
    const a=[0,1,2].map(k=>P[A*3+k]),y=[0,1,2].map(k=>P[Z*3+k]),u=nz(y.map((v,k)=>v-a[k])),med=a.map((v,k)=>(v+y[k])/2);let w=null,an=0;const de=i=>{const r=[0,1,2].map(k=>P[i*3+k]-a[k]),h=r[0]*u[0]+r[1]*u[1]+r[2]*u[2];return r.map((v,k)=>v-u[k]*h)};for(const i of V){const r=de(i),l=Math.hypot(...r);if(l>an){an=l;w=r}}if(!w||an<.004){w=X(u,[.3,1,.2]);an=D*.14}w=nz(w);an=Math.max(an,D*.16);
    let no=nz(X(u,w));if(no[1]<0)no=no.map(v=>-v);const s=CR,pun=[a.map((v,k)=>med[k]+(v-med[k])*s),med.map((v,k)=>v+w[k]*an*s*1.05),y.map((v,k)=>med[k]+(v-med[k])*s),med.map((v,k)=>v-w[k]*an*s*1.05)];
    let co=[0,0,0,0];for(const i of V)for(let k=0;k<4;k++)co[k]+=C[i*4+k]/V.length;co=co.map(Math.round);const ge=X(pun[1].map((v,k)=>v-pun[0][k]),pun[2].map((v,k)=>v-pun[0][k])),sg=ge[0]*no[0]+ge[1]*no[1]+ge[2]*no[2]>0;
    for(const cara of[1,-1]){const o=z.P.length/3;pun.forEach((v,k)=>{z.P.push(...v);z.N.push(...nz(no.map((x,e)=>x*cara+(k%2?(k===1?1:-1)*w[e]*.35:0))));const i=k===0?A:k===2?Z:A;z.U.push(k%2?(U[A*2]+U[Z*2])/2:U[i*2],k%2?(U[A*2+1]+U[Z*2+1])/2:U[i*2+1]);z.C.push(...co)});z.I.push(...((cara>0)===sg?[o,o+1,o+2,o,o+2,o+3]:[o,o+2,o+1,o,o+3,o+2]))}}}
  if(q.I.length){pon(R,br,mr,mR,mat,q);nr+=q.I.length/3;ar=1}if(z.I.length){pon(H,bh,mh,mH,mat,z);nh+=z.I.length/3;ah=1}}
 if(ah)eh.addChild(H.createNode(n.getName().replace('plantas','plantas_hojas')).setMesh(mH));if(ar)er.addChild(R.createNode(n.getName()).setMesh(mR))}
await io.write(sh,H);await io.write(sr,R);console.log('hojas',hubo,'->',nh,'triángulos; resto',nr);
