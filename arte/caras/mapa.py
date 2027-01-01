# Lo fino de la cara (pliegues, arrugas, labios) en una imagen vista de frente: R,G = cuánto sube la piel por metro a lo ancho y a lo alto, B = hueco, A = dónde vale
from com import *
from ajusta import nor,suelda,ss
from mathutils.bvhtree import BVHTree
from scipy.ndimage import gaussian_filter
from PIL import Image
import sys,scipy.sparse as sp
X0,X1,Y0,Y1=-.08,.08,.68,.92;W,H=512,768;TOPE=2.
P0,F0,U,N0=lee('piel');pri,inv=suelda(P0);Pw=P0[pri]
def normales(a,bt=None,tn=None,T=None,TF=None):
    Q=a['P']+a['R'];F=inv[F0];n1=nor(Pw,F)[inv];n2=nor(Q[pri],F)
    # la luz de cada punto, la de la cara de Meshy en ese sitio: donde los puntos están muy juntos (bajo la nariz) la de nuestra malla sale arrugada
    w0=(a['zona']*a['lejos'])[pri];m2=n2.copy();Qp=Q[pri]
    for v in np.where(w0>.01)[0]:
        g=bt.find_nearest(Vector(Qp[v]),.006)
        if g[0] is None:continue
        q=tn[TF[g[2]]].mean(0);c=q@n2[v]/max(np.linalg.norm(q),1e-9)
        if c>.1:m2[v]=n2[v]+(q/np.linalg.norm(q)-n2[v])*ss(.1,.5,c)
    n2=m2/np.linalg.norm(m2,axis=1,keepdims=True);n2=n2[inv];n1b=nor(Q[pri],F)[inv]
    # giro que lleva n1 a n2, aplicado a la normal de siempre; dentro de la cara, la lisa
    k=np.cross(n1,n1b);c=(n1*n1b).sum(1,keepdims=True);r=N0*c+np.cross(k,N0)+k*(k*N0).sum(1,keepdims=True)/np.maximum(1+c,.1)
    w=(a['zona']*a['lejos'])[:,None];r=r*(1-w)+n2*w;return Q,r/np.linalg.norm(r,axis=1,keepdims=True)
def hueco(T,TF,tn):
    p2,i2=suelda(T);V=T[p2];E=i2[TF];E=np.r_[E[:,[0,1]],E[:,[1,2]],E[:,[2,0]]];n=len(V);A=sp.csr_matrix((np.ones(2*len(E)),(np.r_[E[:,0],E[:,1]],np.r_[E[:,1],E[:,0]])),(n,n));A=sp.diags(1/np.maximum(np.asarray(A.sum(1)).ravel(),1))@A
    S=V.copy()
    for _ in range(14):S=A@S
    h=((S-V)*tn[p2]).sum(1)
    for _ in range(2):h=A@h
    return h[i2]*1000
if __name__=='__main__':
  br=BVHTree.FromPolygons(P0.tolist(),F0.tolist())
  for k in sys.argv[1:] or MS:
    a=np.load(f'a_{k}.npz');z=np.load(f'{k}.npz');T,TF=z['P'],z['F'];p2,i2=suelda(T);tn=nor(T[p2],i2[TF])[i2];bt=BVHTree.FromPolygons(T.tolist(),TF.tolist());hu=hueco(T,TF,tn);Q,N=normales(a,bt,tn,T,TF)
    Z=np.full((H,W),np.nan);VN=nor(Pw,inv[F0])[inv];o=np.zeros((H,W,4));o[...,:2]=0;fd=[]
    def bar(p,A,B,C):
        v0,v1,v2=B-A,C-A,p-A;d00,d01,d11,d20,d21=v0@v0,v0@v1,v1@v1,v2@v0,v2@v1;d=d00*d11-d01*d01
        if abs(d)<1e-18:return np.array([1.,0,0])
        v=(d11*d20-d01*d21)/d;w=(d00*d21-d01*d20)/d;return np.array([1-v-w,v,w])
    for j in range(H):
        y=Y1-(j+.5)/H*(Y1-Y0)
        for i in range(W):
            x=X0+(i+.5)/W*(X1-X0);h=br.ray_cast(Vector((x,y,.3)),Vector((0,0,-1)))
            if h[0] is None or h[0][2]<-.03:continue
            Z[j,i]=h[0][2];t=F0[h[2]];A,B,C=P0[t]
            b=bar(np.array(h[0]),A,B,C);w=(a['zona'][t]*a['lejos'][t])@b;fi=ss(.22,.50,(b@VN[t])[2])
            if w<=.004:continue
            o[j,i]=[0,0,0,w]
            q=b@Q[t];n=b@N[t];n/=np.linalg.norm(n);g=bt.find_nearest(Vector(q),.01)
            if g[0] is None:continue
            tt=TF[g[2]];bb=np.clip(bar(np.array(g[0]),*T[tt]),0,1);m=bb@tn[tt];m/=np.linalg.norm(m);c=m@n
            if c<.25:continue
            fi*=1-ss(.0008,.0022,g[3]);gr=n-m/c
            M=np.array([[B[0]-A[0],C[0]-A[0]],[B[1]-A[1],C[1]-A[1]]]);
            try:J=np.c_[Q[t[1]]-Q[t[0]],Q[t[2]]-Q[t[0]]]@np.linalg.inv(M)
            except np.linalg.LinAlgError:continue
            o[j,i]=[fi*(gr@J[:,0]),fi*(gr@J[:,1]),fi*(bb@hu[tt]),w]
    z_=np.nan_to_num(Z,nan=-.1);salto=np.maximum(np.abs(np.diff(z_,axis=0,prepend=z_[:1])),np.abs(np.diff(z_,axis=1,prepend=z_[:,:1])))>.0016
    from scipy.ndimage import distance_transform_edt;o[...,:3]*=ss(1.5,7,distance_transform_edt(~salto))[...,None];al=o[...,3]>0;print(k,'pendiente p99',np.percentile(np.abs(o[al][:,:2]),99),'hueco p95 mm',np.percentile(o[al][:,2],95),'fuera',(np.abs(o[al][:,:2])>TOPE).mean())
    m=gaussian_filter(al.astype(float),.7);f=[gaussian_filter(np.clip(o[...,c],-TOPE,TOPE),.7)/np.maximum(m,1e-3) for c in (0,1)];cv=np.clip((o[...,2]-.04)/.9,0,1)**.8
    im=np.stack([f[0]/TOPE*.5+.5,f[1]/TOPE*.5+.5,gaussian_filter(cv,.8),gaussian_filter(o[...,3],1.5)*al],-1);im[~al]=[.5,.5,0,0]
    im=(np.clip(im,0,1)*255+.5).astype(np.uint8);Image.fromarray(im).save(f'cara_{k}.png');Image.fromarray(im).save(f'cara_{k}.webp',quality=90,method=6,exact=True);Image.fromarray(im[...,:3]).save(f'cm_{k}.png');Image.fromarray(im[...,3]).save(f'ca_{k}.png')
    np.savez(f'n_{k}.npz',Q=Q,N=N)
