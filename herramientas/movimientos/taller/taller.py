# EL TALLER: mide cuánto entra el cuerpo en el objeto y cierra los dedos hasta tocar.
import sys;sys.path.insert(0,'.')
from car import *
JS=r"""()=>{const V=K.yoV.huesos.Hips.position.constructor,M4=K.yoV.grupo.matrixWorld.constructor;
 // vértices de una malla vestida, ya doblados, en el mundo
 const piel=(m,quiere)=>{const G=m.geometry,P=G.attributes.position,I=G.attributes.skinIndex,W=G.attributes.skinWeight,I2=G.attributes.skinIndex2,W2=G.attributes.skinWeight2,B=m.skeleton.boneMatrices,bm=m.bindMatrix,bi=m.bindMatrixInverse,mw=m.matrixWorld,o=[],v=new V,t=new V,a=new M4;const US=new Set(G.index?G.index.array:[...Array(P.count).keys()]);
  for(const i of US){if(quiere&&!quiere(I,W,i))continue;v.fromBufferAttribute(P,i).applyMatrix4(bm);t.set(0,0,0);let s=0;for(const[II,WW]of[[I,W],[I2,W2]])if(II)for(let k=0;k<II.itemSize;k++){const w=WW.array[i*WW.itemSize+k]*(WW.normalized?(WW.array instanceof Uint8Array?1/255:1/65535):1);if(!w)continue;const j=II.array[i*II.itemSize+k]*16,x=v.x,y=v.y,z=v.z;t.x+=w*(B[j]*x+B[j+4]*y+B[j+8]*z+B[j+12]);t.y+=w*(B[j+1]*x+B[j+5]*y+B[j+9]*z+B[j+13]);t.z+=w*(B[j+2]*x+B[j+6]*y+B[j+10]*z+B[j+14]);s+=w}
   t.divideScalar(s||1).applyMatrix4(bi).applyMatrix4(mw);o.push([i,t.clone()])}return o};
 const TRI=new Map,tris=g=>{let r=TRI.get(g);if(r)return r;const P=g.attributes.position,I=g.index?g.index.array:[...Array(P.count).keys()];r=[];for(let k=0;k<I.length;k+=3)r.push([0,1,2].map(q=>[P.getX(I[k+q]),P.getY(I[k+q]),P.getZ(I[k+q])]));g.computeBoundingBox();TRI.set(g,r);return r};
 const dist2=(p,[a,b,c])=>{const s=(x,y)=>[x[0]-y[0],x[1]-y[1],x[2]-y[2]],d=(x,y)=>x[0]*y[0]+x[1]*y[1]+x[2]*y[2],ab=s(b,a),ac=s(c,a),ap=s(p,a),d1=d(ab,ap),d2=d(ac,ap),L=q=>{const e=s(p,q);return d(e,e)},P=(u,w)=>[a[0]+ab[0]*u+ac[0]*w,a[1]+ab[1]*u+ac[1]*w,a[2]+ab[2]*u+ac[2]*w];if(d1<=0&&d2<=0)return L(a);const bp=s(p,b),d3=d(ab,bp),d4=d(ac,bp);if(d3>=0&&d4<=d3)return L(b);const vc=d1*d4-d3*d2;if(vc<=0&&d1>=0&&d3<=0)return L(P(d1/(d1-d3),0));const cp=s(p,c),d5=d(ab,cp),d6=d(ac,cp);if(d6>=0&&d5<=d6)return L(c);const vb=d5*d2-d1*d6;if(vb<=0&&d2>=0&&d6<=0)return L(P(0,d2/(d2-d6)));const va=d3*d6-d5*d4;if(va<=0&&d4-d3>=0&&d5-d6>=0){const w=(d4-d3)/(d4-d3+d5-d6);return L(P(1-w,w))}const n=1/(va+vb+vc);return L(P(vb*n,vc*n))};
 // dentro (número de cortes de tres rayos) y profundidad en mm, en las medidas del objeto
 const corta=(p,D,T)=>{let n=0;for(const[a,b,c]of T){const e1=[b[0]-a[0],b[1]-a[1],b[2]-a[2]],e2=[c[0]-a[0],c[1]-a[1],c[2]-a[2]],h=[D[1]*e2[2]-D[2]*e2[1],D[2]*e2[0]-D[0]*e2[2],D[0]*e2[1]-D[1]*e2[0]],k=e1[0]*h[0]+e1[1]*h[1]+e1[2]*h[2];if(Math.abs(k)<1e-12)continue;const s=[p[0]-a[0],p[1]-a[1],p[2]-a[2]],u=(s[0]*h[0]+s[1]*h[1]+s[2]*h[2])/k;if(u<0||u>1)continue;const q=[s[1]*e1[2]-s[2]*e1[1],s[2]*e1[0]-s[0]*e1[2],s[0]*e1[1]-s[1]*e1[0]],w=(D[0]*q[0]+D[1]*q[1]+D[2]*q[2])/k;if(w<0||u+w>1)continue;if((e2[0]*q[0]+e2[1]*q[1]+e2[2]*q[2])/k>1e-7)n++}return n&1};
 const RY=[[.577,.211,.789],[-.31,.88,.36],[.12,-.43,.895]];
 window.TA={piel,prof(ps,b){const T=tris(b.geometry),B=b.geometry.boundingBox,inv=b.matrixWorld.clone().invert(),esc=b.getWorldScale(new V).x,o=[];for(const[i,w]of ps){const q=w.clone().applyMatrix4(inv);if(q.x<B.min.x||q.x>B.max.x||q.y<B.min.y||q.y>B.max.y||q.z<B.min.z||q.z>B.max.z)continue;const p=q.toArray();if(RY.reduce((s,r)=>s+corta(p,r,T),0)<2)continue;let m=1e9;for(const t of T){const d=dist2(p,t);if(d<m)m=d}o.push([Math.sqrt(m)*esc*1000,i,p.map(x=>+x.toFixed(3))])}return o.sort((a,b)=>b[0]-a[0])},
  cerca(ps,b){const T=tris(b.geometry),inv=b.matrixWorld.clone().invert();let m=1e9;for(const[i,w]of ps){const p=w.clone().applyMatrix4(inv).toArray();for(const t of T){const d=dist2(p,t);if(d<m)m=d}}return Math.sqrt(m)*1000},
  mallas(){const o=[];K.yoV.grupo.traverse(m=>{if(m.isSkinnedMesh&&m.visible&&!/^(ojos|parpados|pelo|barba)/.test(m.name))o.push(m)});return o},
  // zonas: por el hueso que más manda
  zona(m,I,W,i){let k=0,b=-1;for(let q=0;q<I.itemSize;q++){const w=W.array[i*W.itemSize+q];if(w>b){b=w;k=I.array[i*I.itemSize+q]}}const n=m.skeleton.bones[k]?.name||'aux';return /_(l|r)$/.test(n)?'dedos':/Hand/.test(n)?'mano':/ForeArm/.test(n)?'antebrazo':/Arm/.test(n)?'brazo':/Leg|Foot|Toe/.test(n)?'pierna':n==='aux'?'aux'+k:'tronco'},
  mide(){const b=K.yoV.bulto;K.yoV.grupo.updateMatrixWorld(true);const Z={};for(const m of TA.mallas()){m.skeleton.update();const I=m.geometry.attributes.skinIndex,W=m.geometry.attributes.skinWeight,ps=piel(m),r=TA.prof(ps,b);for(const[d,i,p]of r){const z=(/^piel/.test(m.name)?'piel ':'ropa ')+TA.zona(m,I,W,i);if(!Z[z]||d>Z[z][0])Z[z]=[Math.round(d*10)/10,(Z[z]?.[1]||0)+1,p];else Z[z][1]++}}return Z}};return TA.mallas().map(m=>[m.name,Object.keys(m.geometry.attributes)])}"""
if __name__=='__main__':
    Q=[int(x) for x in sys.argv[1].split(',')];KS=[int(x) for x in sys.argv[2].split(',')];N=int(sys.argv[3]) if len(sys.argv)>3 else 6;NOM=['barril','caja','saco','fardo'];TP=['serie','bajo','alto gordo','ella baja','ella alta']
    with sync_playwright() as p:
        c=C(p,200,200);print(c.g.evaluate(JS))
        for q in Q:
            c.viste(q)
            for k in KS:
                c.g.evaluate("k=>{K.tec.clear();lleva(k,30);K.tec.add('KeyW');0}",k);c.pasa(26);Z={}
                for i in range(N):
                    c.pasa(3,.88/N/3)
                    for z,(d,n,pt) in c.g.evaluate("TA.mide()").items():
                        if z not in Z or d>Z[z][0]:Z[z]=[d,n,pt]
                print(TP[q],NOM[k],{z:(v[0],v[1],v[2]) for z,v in sorted(Z.items(),key=lambda x:-x[1][0])},flush=True)
        print(c.g.errores[:3]);c.b.close()
