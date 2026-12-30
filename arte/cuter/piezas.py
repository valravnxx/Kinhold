"""Piezas cerradas para los barcos de Kinhold 2. Coordenadas del juego: x babor, y arriba, z proa (metros); y=0 es el agua."""
import numpy as np
A=np.asarray
def nz(v): v=A(v,float); return v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-9)
PIEL={}      # id(lista de caras) -> (lista, uv por esquina): por dónde va la veta de cada pieza
TIPO=dict(madera=0,pintada=1,hierro=2,cabo=3,lona=4,cal=5,teja=6,piedra=7,arena=8,hoja=9,bronce=10,vidrio=11,luz=12,liso=13)
MATERIA={}   # color -> tipo; lo llena cada taller
def rgb(h): return tuple(int(h[i:i+2],16)/255 for i in (1,3,5))
class Taller:
    def __init__(s): s.p=[]; s.r=np.random.default_rng(1710)
    def pon(s,grupo,V,F,col,var=0.,nombre='',flip=False,tipo=None):
        """V vertices, F triangulos; se orienta hacia fuera por el volumen"""
        uv=PIEL.get(id(F));uv=uv[1] if uv is not None and uv[0] is F else None
        V=A(V,float);F=A(F,int);a,b,c=V[F[:,0]],V[F[:,1]],V[F[:,2]]
        if uv is None:   # caja o tabla suelta: la veta va por su lado más largo
            q=V-V.mean(0);_,_,E=np.linalg.svd(q[:: max(1,len(q)//400)],full_matrices=False);L=q@E.T;n=np.abs(np.cross(b-a,c-a)@E.T);k=n.argmax(1);u=np.where(k==0,1,0);v=np.where(k==2,1,2);uv=np.stack([np.take_along_axis(L[F],u[:,None,None].repeat(3,1),2)[...,0],np.take_along_axis(L[F],v[:,None,None].repeat(3,1),2)[...,0]],-1)
        if np.einsum('ij,ij->i',a-V.mean(0),np.cross(b-a,c-a)).sum()<0:F=F[:,::-1];uv=uv[:,::-1]
        t=TIPO[tipo] if tipo else MATERIA.get(col,0) if isinstance(col,str) else 0
        k=A(rgb(col) if isinstance(col,str) else col)*(1+s.r.uniform(-var,var))*(1+s.r.uniform(-var,var,3)*.25)
        s.p.append((grupo,V,F,np.clip(k,0,1),nombre,uv+s.r.uniform(0,7,2) if t not in(3,) else uv,t,s.r.uniform(.05,.95)))
def rot(ax=0,ay=0,az=0):
    c,s=np.cos,np.sin
    X=A([[1,0,0],[0,c(ax),-s(ax)],[0,s(ax),c(ax)]]);Y=A([[c(ay),0,s(ay)],[0,1,0],[-s(ay),0,c(ay)]]);Z=A([[c(az),-s(az),0],[s(az),c(az),0],[0,0,1]])
    return Y@X@Z
def rejilla(P,cerrar_u=False):
    """malla de filas P[i][j]; j siempre cerrado; tapas en i"""
    P=A(P,float);n,m=P.shape[:2];V=P.reshape(-1,3).tolist();F=[];UV=[]
    ce=P.mean(1);du=np.linalg.norm(np.diff(np.r_[ce,ce[:1]],axis=0),axis=1)
    if du[:-1].sum()<1e-6:du=np.linalg.norm(np.diff(np.r_[P[:,0],P[:1,0]],axis=0),axis=1)
    U=np.r_[0,np.cumsum(du)];pe=np.linalg.norm(np.roll(P,-1,1)-P,axis=2).mean(0);W=np.r_[0,np.cumsum(pe)];Rm=W[-1]/6.283
    for i in range(n if cerrar_u else n-1):
        a=i*m;b=((i+1)%n)*m
        for j in range(m):
            k=(j+1)%m;F+=[(a+j,a+k,b+k),(a+j,b+k,b+j)];x,y,z,w=(U[i],W[j]),(U[i],W[j+1]),(U[i+1],W[j+1]),(U[i+1],W[j]);UV+=[(x,y,z),(x,z,w)]
    if not cerrar_u:
        for i,fl in((0,1),(n-1,0)):
            c=len(V);V.append(P[i].mean(0).tolist());a=i*m
            for j in range(m):
                k=(j+1)%m;F.append((c,a+k,a+j) if fl else (c,a+j,a+k));g=2*np.pi/m;x,y,z=(0,0),(Rm*np.cos(j*g),Rm*np.sin(j*g)),(Rm*np.cos((j+1)*g),Rm*np.sin((j+1)*g));UV.append((x,z,y) if fl else (x,y,z))
    PIEL[id(F)]=(F,A(UV,float));return V,F
def caja(c,t,R=None,ch=.012):
    """caja con todos los cantos matados"""
    h=A(t,float)/2;ch=min(ch,h.min()*.6);S=[]
    a,b=h[0],h[2];o=[(-a+ch,-b),(a-ch,-b),(a,-b+ch),(a,b-ch),(a-ch,b),(-a+ch,b),(-a,b-ch),(-a,-b+ch)]
    for y,e in((-h[1],ch),(-h[1]+ch,0),(h[1]-ch,0),(h[1],ch)):
        f=lambda v,m:np.sign(v)*(abs(v)-e if abs(v)>=m-ch-1e-9 else abs(v))
        S.append([(f(x,a),y,f(z,b)) for x,z in o])
    V,F=rejilla(S);V=A(V);F=list(F)
    if R is not None:V=V@A(R).T
    return V+A(c),F
def marco(T,arr=(0,1,0)):
    T=nz(T);u=A(arr,float);u=np.where(abs(T@u)[...,None]>.97,A([0,0,1.]),u);X=nz(np.cross(u,T));Y=np.cross(T,X);return X,Y
def tubo(P,r,n=8,arr=(0,1,0),ap=1.):
    """barre un circulo de radio r (numero o lista) por P"""
    P=A(P,float);T=np.gradient(P,axis=0) if len(P)>2 else np.repeat((P[-1:]-P[:1]),len(P),0);X,Y=marco(T,arr);r=np.broadcast_to(r,(len(P),))
    a=np.arange(n)*2*np.pi/n+np.pi/n
    return rejilla([[p+x*np.cos(t)*q+y*np.sin(t)*q*ap for t in a] for p,x,y,q in zip(P,X,Y,r)])
def perfil(P,poly,X=None,Y=None,arr=(0,1,0)):
    """barre un poligono cerrado (coordenadas en X,Y del marco) por P"""
    P=A(P,float);T=np.gradient(P,axis=0);
    if X is None:X,Y=marco(T,arr)
    X=np.broadcast_to(X,P.shape);Y=np.broadcast_to(Y,P.shape)
    return rejilla([[p+x*a+y*b for a,b in poly] for p,x,y in zip(P,X,Y)])
def torno(c,pf,n=16,R=None):
    """revolucion sobre y: pf = [(radio, altura)…]"""
    a=np.arange(n)*2*np.pi/n
    V,F=rejilla([[(r*np.cos(t),y,r*np.sin(t)) for t in a] for r,y in pf]);V=A(V)
    if R is not None:V=V@A(R).T
    return V+A(c),F
def aro(c,R0,r,n=20,m=6,Rm=None):
    a=np.arange(n)*2*np.pi/n;b=np.arange(m)*2*np.pi/m
    V,F=rejilla([[((R0+r*np.cos(q))*np.cos(p),r*np.sin(q),(R0+r*np.cos(q))*np.sin(p)) for q in b] for p in a],True);V=A(V)
    if Rm is not None:V=V@A(Rm).T
    return V+A(c),F
def lamina(G,N,e):
    """hoja G[i][j] engrosada e a cada lado de N: volumen cerrado"""
    G=A(G,float);n,m=G.shape[:2];N=np.broadcast_to(A(N,float),G.shape);a=(G+N*e).reshape(-1,3);b=(G-N*e).reshape(-1,3);V=np.r_[a,b];k=n*m;F=[]
    q=lambda i,j:i*m+j
    for i in range(n-1):
        for j in range(m-1):
            w,x,y,z=q(i,j),q(i,j+1),q(i+1,j+1),q(i+1,j);F+=[(w,x,y),(w,y,z),(k+w,k+y,k+x),(k+w,k+z,k+y)]
    bo=[q(0,j) for j in range(m)]+[q(i,m-1) for i in range(1,n)]+[q(n-1,j) for j in range(m-2,-1,-1)]+[q(i,0) for i in range(n-2,0,-1)]
    for a0,b0 in zip(bo,bo[1:]+bo[:1]):F+=[(b0,a0,k+a0),(b0,k+a0,k+b0)]
    return V,F
def normales(V,F,ang=38):
    """normal por esquina: suaviza solo entre caras que forman menos de ang grados"""
    a,b,c=V[F[:,0]],V[F[:,1]],V[F[:,2]];g=np.cross(b-a,c-a);u=nz(g);n=len(V);cs=np.cos(np.radians(ang))
    ic=F.reshape(-1);fc=np.repeat(np.arange(len(F)),3);o=np.argsort(ic,kind='stable');ini=np.searchsorted(ic[o],np.arange(n+1));cu=np.diff(ini);out=np.zeros((len(ic),3))
    for d in range(cu.max()):
        # vecina d-esima del vertice de cada esquina
        k=ini[ic]+d;ok=d<cu[ic];f2=fc[o[np.minimum(k,len(o)-1)]];ok&=np.einsum('ij,ij->i',u[fc],u[f2])>cs;out+=np.where(ok[:,None],g[f2],0)
    return nz(out).reshape(-1,3,3)
def estanca(F):
    e=np.sort(np.r_[F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]],1);_,c=np.unique(e,axis=0,return_counts=True);return int((c!=2).sum())
