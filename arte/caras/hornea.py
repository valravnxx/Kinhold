# De cada punto de la cara vista de frente: la luz exacta de la cara de Meshy, sus pliegues finos y anchos y lo metido que está (sombra de rincón). Sale h_<cara>.npz
from com import *
from ajusta import nor,suelda,ss
from mapa import normales,P0,F0,U,N0,X0,X1,Y0,Y1,W,H
from mathutils.bvhtree import BVHTree
import sys,scipy.sparse as sp
def curva(T,TF,tn,it):
    p2,i2=suelda(T);V=T[p2];E=i2[TF];E=np.r_[E[:,[0,1]],E[:,[1,2]],E[:,[2,0]]];n=len(V);A=sp.csr_matrix((np.ones(2*len(E)),(np.r_[E[:,0],E[:,1]],np.r_[E[:,1],E[:,0]])),(n,n));A=sp.diags(1/np.maximum(np.asarray(A.sum(1)).ravel(),1))@A;S=V.copy()
    for _ in range(it):S=A@S
    return (((S-V)*tn[p2]).sum(1))[i2]*1000
def bar(p,A,B,C):
    v0,v1,v2=B-A,C-A,p-A;d00,d01,d11,d20,d21=v0@v0,v0@v1,v1@v1,v2@v0,v2@v1;d=d00*d11-d01*d01
    if abs(d)<1e-18:return np.array([1.,0,0])
    v=(d11*d20-d01*d21)/d;w=(d00*d21-d01*d20)/d;return np.array([1-v-w,v,w])
k=sys.argv[1];a=np.load(f'{DIR}a_{k}.npz');z=np.load(f'{DIR}{k}.npz');T,TF=z['P'],z['F'];p2,i2=suelda(T);tn=nor(T[p2],i2[TF])[i2];bt=BVHTree.FromPolygons(T.tolist(),TF.tolist());br=BVHTree.FromPolygons(P0.tolist(),F0.tolist())
Q,N=normales(a,bt,tn,T,TF);np.savez(f'{DIR}n_{k}.npz',Q=Q,N=N);fino=curva(T,TF,tn,5);ancho=curva(T,TF,tn,60);VN=nor(P0[suelda(P0)[0]],suelda(P0)[1][F0])[suelda(P0)[1]]
o={q:np.zeros((H,W)+((3,) if q in 'nv' else (2,) if q=='uv' else ())) for q in ('n','v','uv','z','fino','ancho','zona','ojo','cara','d')};o['z'][:]=-1;pt=np.zeros((H,W,3))
for j in range(H):
    y=Y1-(j+.5)/H*(Y1-Y0)
    for i in range(W):
        x=X0+(i+.5)/W*(X1-X0);h=br.ray_cast(Vector((x,y,.3)),Vector((0,0,-1)))
        if h[0] is None or h[0][2]<-.04:continue
        t=F0[h[2]];b=bar(np.array(h[0]),*P0[t]);o['z'][j,i]=h[0][2];o['uv'][j,i]=b@U[t];o['zona'][j,i]=b@a['zona'][t];o['ojo'][j,i]=b@a['lejos'][t];o['cara'][j,i]=(b@VN[t])[2];n=b@N[t];o['v'][j,i]=n/np.linalg.norm(n)
        q=b@Q[t];g=bt.find_nearest(Vector(q),.012)
        if g[0] is None:o['n'][j,i]=o['v'][j,i];pt[j,i]=q;o['d'][j,i]=1;continue
        tt=TF[g[2]];bb=np.clip(bar(np.array(g[0]),*T[tt]),0,1);m=bb@tn[tt];o['n'][j,i]=m/np.linalg.norm(m);pt[j,i]=g[0];o['d'][j,i]=g[3];o['fino'][j,i]=bb@fino[tt];o['ancho'][j,i]=bb@ancho[tt]
# sombra de rincón, a media resolución
rng=np.random.default_rng(3);R=rng.normal(size=(40,3));R/=np.linalg.norm(R,axis=1,keepdims=True);ao=np.ones((H//2,W//2))
for j in range(H//2):
    for i in range(W//2):
        J,I=2*j,2*i
        if o['zona'][J,I]<=0:continue
        n=o['n'][J,I];p=pt[J,I]+n*.0006;s=0
        for r in R:
            v=r+n;l=np.linalg.norm(v)
            h=bt.ray_cast(Vector(p),Vector(v/l),.035)
            if h[0] is not None:s+=1-h[3]/.035*.7
        ao[j,i]=1-s/40
np.savez_compressed(f'{DIR}h_{k}.npz',ao=ao,pt=pt,**o);print(k,'ao',ao.min(),'fino',np.percentile(o['fino'],[1,99]),'ancho',np.percentile(o['ancho'],[1,99]))
