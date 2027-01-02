# La nariz vista desde abajo (40 grados): de frente no se ve su parte de abajo. R y G, hacia dónde mira la piel, en el marco de esa vista; B, sombra de rincón; A, lo que de frente queda tapado.
from com import *
from ajusta import nor,suelda,ss
from hornea_b import bar
from mapa import P0,F0
from mathutils.bvhtree import BVHTree
from scipy.ndimage import gaussian_filter as G
from PIL import Image
import sys
a_=np.radians(40);e=np.array([0,-np.sin(a_),np.cos(a_)]);u=np.array([0,np.cos(a_),np.sin(a_)]);X=.032;V0,V1=.612,.692;S=256
k=sys.argv[1];a=np.load(f'{DIR}a_{k}.npz');z=np.load(f'{DIR}{k}.npz');T,TF=z['P'],z['F'];p2,i2=suelda(T);tn=nor(T[p2],i2[TF])[i2];bt=BVHTree.FromPolygons(T.tolist(),TF.tolist());br=BVHTree.FromPolygons(P0.tolist(),F0.tolist());Q=P0+a['R'];pri,inv=suelda(P0);vn=nor(Q[pri],inv[F0])[inv]
N=np.zeros((S,S,3));N[...,2]=1;ao=np.ones((S,S));hid=np.zeros((S,S));rng=np.random.default_rng(3);R=rng.normal(size=(56,3));R/=np.linalg.norm(R,axis=1,keepdims=True);bad=0
for j in range(S):
    v=V1-(j+.5)/S*(V1-V0)
    for i in range(S):
        x=-X+(i+.5)/S*2*X;o=np.array([x,0,0])+u*v+e*.5
        # el plano de la vista pasa por el origen: el punto se busca a lo largo de la mirada
        h=br.ray_cast(Vector(o),Vector(-e))
        # el labio tapa desde abajo la franja que va de él a la nariz: se sigue hasta dar con lo que interesa (de 764,5 mm para arriba)
        for _ in range(6):
            if h[0] is None or h[0][1]>=.7645+DN:break
            h=br.ray_cast(h[0]+Vector(-e*1e-4),Vector(-e))
        if h[0] is None:continue
        p=np.array(h[0]);t=F0[h[2]];b=bar(p,*P0[t]);q=b@Q[t];n0=b@vn[t];n0/=np.linalg.norm(n0)
        f=br.ray_cast(Vector((p[0],p[1],.3)),Vector((0,0,-1)));hid[j,i]=ss(.0006,.0020,f[0][2]-p[2]) if f[0] is not None else 0
        # el punto de la cara de Meshy que se ve desde abajo en ese sitio; si no cuadra, el más cercano
        g=bt.find_nearest(Vector(q),.006)
        if g[0] is None:N[j,i]=n0;bad+=1;continue
        tt=TF[g[2]];bb=np.clip(bar(np.array(g[0]),*T[tt]),0,1);m=bb@tn[tt];m/=np.linalg.norm(m);cc=ss(.1,.6,m@n0);m=m*cc+n0*(1-cc);m/=np.linalg.norm(m);N[j,i]=m
        w=np.array(g[0])+m*.0005;s=0
        for r in R[::2] if (i+j)%2 else R[1::2]:
            d=r+m;d/=np.linalg.norm(d);c=bt.ray_cast(Vector(w),Vector(d),.022)
            if c[0] is not None:s+=1-c[3]/.022*.7
        ao[j,i]=1-s/28
M=np.dstack([N[...,0],N@u,N@e]);M=np.dstack([G(M[...,c],2.2) for c in range(3)]);M/=np.linalg.norm(M,axis=-1,keepdims=True);M[...,2]=np.maximum(M[...,2],0)
im=np.dstack([M[...,0]*.5+.5,M[...,1]*.5+.5,G(ao,2.2),G(hid,2.5)]);im=(np.clip(im,0,1)*255+.5).astype(np.uint8);im[...,3]=np.maximum(im[...,3],1)
Image.fromarray(im).save(f'{DIR}sal/{k}_nariz.webp',quality=92,method=6,exact=True);Image.fromarray(np.hstack([im[...,:3],np.repeat(im[...,3:],3,2)])).save(f'{DIR}bn_{k}.png');print(k,'sin dato',bad,'ao min',ao.min())
