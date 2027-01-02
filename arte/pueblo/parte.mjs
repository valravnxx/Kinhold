// node parte.mjs <calle.glb> <carpeta> [A|D|G|B]. B, el barrio pesquero de Puerto Aldaba: tal cual, solo cortado. calle.glb -> trozos: quita lo que estorba al juego, mueve los dos norays y corta en cuadros de 36 m
import {NodeIO} from '@gltf-transform/core';import {ALL_EXTENSIONS} from '@gltf-transform/extensions';import {MeshoptDecoder} from 'meshoptimizer';import {dequantize} from '@gltf-transform/functions';import {Document} from '@gltf-transform/core';
await MeshoptDecoder.ready;const io=new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({'meshopt.decoder':MeshoptDecoder});
const d=await io.read(process.argv[2]);await d.transform(dequantize());
const ID=process.argv[4]||'A',NO=ID==='A'?{mueve:[[38,-2],[64,-3.8]],quita:[47,56]}:{mueve:[[65,-4.8]],quita:[46,56]};const S={};let girada=0,quit=0,mov=0,cort=0;
for(const n of d.getRoot().listNodes()){const me=n.getMesh();if(!me)continue;let nom='';for(let q=n;q;q=q.getParentNode?.())nom=nom||q.getName();nom=nom.replace(/_t\d+_\d+$/,'');const M=n.getWorldMatrix();
 for(const p of me.listPrimitives()){const mat=p.getMaterial().getName(),P=p.getAttribute('POSITION'),N=p.getAttribute('NORMAL'),U=p.getAttribute('TEXCOORD_0'),C=p.getAttribute('COLOR_0'),I=p.getIndices().getArray();
  const nv=P.getCount(),W=new Float32Array(nv*3),v=[];for(let i=0;i<nv;i++){P.getElement(i,v);for(let k=0;k<3;k++)W[i*3+k]=M[k]*v[0]+M[4+k]*v[1]+M[8+k]*v[2]+M[12+k]}
  // componentes conexas por posición, para quitar o mover cosas enteras
  const key=new Map(),rep=new Int32Array(nv),pa=new Int32Array(nv);for(let i=0;i<nv;i++){const k=W[i*3].toFixed(3)+','+W[i*3+1].toFixed(3)+','+W[i*3+2].toFixed(3);let r=key.get(k);if(r===undefined){key.set(k,i);r=i}rep[i]=r;pa[i]=i}
  const f=i=>{while(pa[i]!==i){pa[i]=pa[pa[i]];i=pa[i]}return i};for(let t=0;t<I.length;t+=3){const a=f(rep[I[t]]),b=f(rep[I[t+1]]);pa[a]=b;const c=f(rep[I[t+2]]);pa[f(b)]=c}
  const B=new Map();for(let i=0;i<nv;i++){const r=f(rep[i]);let b=B.get(r);if(!b)B.set(r,b=[1e9,1e9,1e9,-1e9,-1e9,-1e9]);for(let k=0;k<3;k++){b[k]=Math.min(b[k],W[i*3+k]);b[k+3]=Math.max(b[k+3],W[i*3+k])}}
  const que=b=>{if(ID==='B'||ID==='S')return 0;const x=(b[0]+b[3])/2,z=(b[2]+b[5])/2,ch=b[3]-b[0]<1.2&&b[5]-b[2]<1.2;if(!ch||nom!=='muelle'||z<4||b[4]<.03)return 0;
   if(Math.abs(Math.abs(x)-1.86)<.42&&b[4]<1.2){for(const[k,d]of NO.mueve)if(Math.abs(z-k)<.42)return d;if(NO.quita.some(k=>Math.abs(z-k)<.42))return b[4]>0&&b[1]>-.3?'q':0}
   if(Math.abs(x)>1.6&&Math.abs(z-(x>0?45.45:48.55))<.75&&b[1]>-.3&&b[4]>.06&&b[4]<1.2&&b[3]-b[0]<.7)return 'q';if(x>.7&&x<1.85&&z>60.3&&z<62.7&&b[1]>-.05)return 'q';if(Math.abs(x+1.45)<.5&&Math.abs(z-51)<.5&&b[1]>-.05)return 'q';return 0};
  const D=new Map();for(const[r,b]of B)D.set(r,que(b));
  for(let i=0;i<nv;i++){const q=D.get(f(rep[i]));if(typeof q==='number'&&q){W[i*3+2]+=q;mov++}}
  // el pie del muelle de Los Hornos: la hilera de losas pegada al muelle quedaba hundida y a oscuras, como una zanja
  const PIE=new Set();if(ID==='G'&&mat==='piedra')for(const[r,b]of B)if(b[2]>-4.6&&b[5]<-3.9&&b[4]<.01&&b[1]>-.2&&Math.abs(b[0]+b[3])<5.6)PIE.add(r);
  for(let i=0;i<nv;i++)if(PIE.has(f(rep[i])))W[i*3+1]+=.035;
  // el árbol de la plaza va con la calle: con las demás plantas se quedaba sin hojas al aligerarlas
  const AR=new Set();if((ID==='G')&&nom.startsWith('plantas'))for(const[r,b]of B)if(b[4]>1.2&&Math.hypot((b[0]+b[3])/2-8,(b[2]+b[5])/2+30.7)<7)AR.add(r);
  // la grúa del muelle de Los Hornos, al otro lado: en este amarran los barcos y el brazo les daba en la jarcia
  const VU=new Set();if(ID==='G')for(const[r,b]of B)if(b[0]>-5.6&&b[3]<-.2&&b[2]>56.6&&b[5]<59.4&&b[1]>-.05&&b[4]>.1)VU.add(r);
  for(let i=0;i<nv;i++)if(VU.has(f(rep[i])))W[i*3]*=-1;
  // los dos pilotes que quedaban en medio de las pasarelas se cortan a ras de tabla
  if(nom==='muelle'&&ID!=='B'&&ID!=='S')for(let i=0;i<nv;i++){const x=W[i*3],z=W[i*3+2];if(W[i*3+1]>-.03&&Math.abs(x)>1.55&&Math.abs(z-(x>0?45.45:48.55))<.75){const b=B.get(f(rep[i]));if(b[1]<-.5&&b[3]-b[0]<.8&&b[5]-b[2]<.8){W[i*3+1]=-.03;cort++}}}
  for(let t=0;t<I.length;t+=3){const r=f(rep[I[t]]);if(D.get(r)==='q'){quit++;continue}const b=VU.has(r)?[-B.get(r)[3],...B.get(r).slice(1,3),-B.get(r)[0],...B.get(r).slice(4)]:B.get(r),x=(W[I[t]*3]+W[I[t+1]*3]+W[I[t+2]*3])/3,z=(W[I[t]*3+2]+W[I[t+1]*3+2]+W[I[t+2]*3+2])/3,ch=b[3]-b[0]<12&&b[5]-b[2]<12,cx=ch?(b[0]+b[3])/2:x,cz=ch?(b[2]+b[5])/2:z;
   const g=nom.startsWith('bote_')?nom:(AR.has(r)?'enseres_arbol':nom)+'_'+Math.floor((cx+(ID==='A'?126:ID==='D'?162:ID==='S'?270:144))/36)+(ID==='S'?'_':'')+Math.floor((cz+126)/36),o=(S[g]??={}),q=(o[mat]??={P:[],N:[],U:[],C:[],I:[],m:new Map()});const vu=VU.has(r);if(vu)girada++;for(const i of vu?[I[t],I[t+2],I[t+1]]:[I[t],I[t+1],I[t+2]]){if(q.de!==p){q.de=p;q.m=new Map()}let k=q.m.get(i);if(k===undefined){k=q.P.length/3;q.m.set(i,k);q.P.push(W[i*3],W[i*3+1],W[i*3+2]);N.getElement(i,v);q.N.push(vu?-v[0]:v[0],v[1],v[2]);U.getElement(i,v);q.U.push(v[0],v[1]);C.getElement(i,v);if(PIE.has(r)&&v.length>3)v[3]=Math.max(v[3],.8);q.C.push(...v.map(x=>Math.round(x*255)))}q.I.push(k)}}}}
console.log('cortados',cort,'quitados',quit,'movidos',mov,'girados',girada);
for(const grupo of['plantas','resto']){const D=new Document(),bu=D.createBuffer(),es=D.createScene(),mm={};let T=0;
 for(const g in S){if((g.startsWith('plantas'))!==(grupo==='plantas'))continue;const me=D.createMesh(g);for(const mat in S[g]){const q=S[g][mat];T+=q.I.length/3;const A=(t,a)=>D.createAccessor().setType(t).setArray(a).setBuffer(bu);me.addPrimitive(D.createPrimitive().setMaterial(mm[mat]??=D.createMaterial(mat)).setIndices(A('SCALAR',new Uint32Array(q.I))).setAttribute('POSITION',A('VEC3',new Float32Array(q.P))).setAttribute('NORMAL',A('VEC3',new Float32Array(q.N))).setAttribute('TEXCOORD_0',A('VEC2',new Float32Array(q.U))).setAttribute('COLOR_0',A('VEC4',new Uint8Array(q.C)).setNormalized(true)))}es.addChild(D.createNode(g).setMesh(me))}
 await io.write(process.argv[3]+'/c_'+grupo+'.glb',D);console.log(grupo,T,Object.keys(S).length)}
