# Más puntos en la cara (solo de cerca): se parten los triángulos de la zona hasta que ninguna arista pase de LARGO. Los de alrededor se parten a medias para que no quede ni una rendija.
# Cada triángulo viejo conserva su número (la ropa los esconde por número); los que nacen van al final.
import numpy as np,json
from quien import DIR,OC,ELLA
B=DIR+'base/';f=lambda k,t,c:np.fromfile(f'{B}piel.{k}',t).reshape(-1,c);me=json.load(open(B+'meta.json'))['meta']['piel'];TT={'Uint8Array':np.uint8,'Uint16Array':np.uint16,'Float32Array':np.float32}
P=list(f('POSITION',np.float32,3).astype(float));N=list(f('NORMAL',np.float32,3).astype(float));U=list(f('TEXCOORD_0',np.float32,2).astype(float));J=list(f('JOINTS_0',TT[me['JOINTS_0'][0]],4).astype(int));W=list(f('WEIGHTS_0',TT[me['WEIGHTS_0'][0]],4).astype(float));F=[tuple(t) for t in f('IDX',np.uint32,3).astype(int)];n0=len(P);t0=len(F)
W=[w/w.sum() for w in W]
def dentro(p):
    x,y,z=abs(p[0]),p[1],p[2]
    if not(.650<y<.875 and z>(0 if ELLA else .018) and x<(.079 if ELLA else .066)):return False   # desde la papada: con triángulos grandes, la sombra de debajo de la barbilla salía a dientes
    return ((x-OC[0])/(.0215 if x>OC[0] else .0185))**2+((y-OC[1])/.0095)**2>1.0
def largo(p):
    x,y,z=abs(p[0]),p[1],p[2];return .0040 if (x<.034 and .728<y<.800 and z>.062) else .0056 if (x<(.074 if ELLA else .056) and .665<y<.856) else .0080
clave=lambda p:tuple(np.round(np.array(p)*2e4).astype(int))
for vuelta in range(4):
    parte={}
    for t in F:
        for a,b in ((t[0],t[1]),(t[1],t[2]),(t[2],t[0])):
            m=(P[a]+P[b])/2;k=tuple(sorted((clave(P[a]),clave(P[b]))))
            if k in parte:continue
            parte[k]=dentro(m) and dentro(P[a])+dentro(P[b])>=1 and np.linalg.norm(P[a]-P[b])>largo(m)
    med={}
    def medio(a,b):
        q=(min(a,b),max(a,b))
        if q not in med:
            P.append((P[a]+P[b])/2);n=N[a]+N[b];N.append(n/np.linalg.norm(n));U.append((U[a]+U[b])/2);d={}
            for v in(a,b):
                for j,w in zip(J[v],W[v]):d[j]=d.get(j,0)+w/2
            o=sorted(d.items(),key=lambda q:-q[1])[:4]+[(0,0)]*4;J.append(np.array([q[0] for q in o[:4]]));w=np.array([q[1] for q in o[:4]]);W.append(w/w.sum());med[q]=len(P)-1
        return med[q]
    G=[];nu=[]
    L2=lambda a,b:np.linalg.norm(P[a]-P[b])
    for t in F:
        s=[parte[tuple(sorted((clave(P[a]),clave(P[b]))))] for a,b in ((t[0],t[1]),(t[1],t[2]),(t[2],t[0]))];c=sum(s);a,b,d=t
        if c==0:G.append(t);continue
        if c==3:m=medio(a,b),medio(b,d),medio(d,a);G.append(m);nu+=[(a,m[0],m[2]),(m[0],b,m[1]),(m[2],m[1],d)];continue
        while not(s[0] and (c==1 or s[1])):a,b,d=b,d,a;s=s[1:]+s[:1]
        m=medio(a,b)
        if c==1:G.append((a,m,d));nu.append((m,b,d));continue
        k=medio(b,d);G.append((m,b,k))
        if L2(a,k)<L2(m,d):nu+=[(a,m,k),(a,k,d)]
        else:nu+=[(a,m,d),(m,k,d)]
    F=G+nu;print('vuelta',vuelta,'puntos',len(P),'triángulos',len(F))
P,N,U,J,W,F=map(np.array,(P,N,U,J,W,F))
# sellada: cada arista (por posición) con sus dos caras, igual que antes
def bordes(P,F):
    _,i=np.unique(np.round(P*2e4).astype(int),axis=0,return_inverse=True);E=i.ravel()[F];E=np.sort(np.r_[E[:,[0,1]],E[:,[1,2]],E[:,[2,0]]],1);E=E[E[:,0]!=E[:,1]];c=np.unique(E,axis=0,return_counts=True)[1];return (c==1).sum(),(c>2).sum()
print('aristas sueltas / de más: antes',bordes(P[:n0],f('IDX',np.uint32,3).astype(int)),'ahora',bordes(P,F),' nuevos',len(P)-n0,len(F)-t0)
np.savez(DIR+'piel_fina.npz',P=P,N=N,U=U,J=J,W=W,F=F,n0=n0,t0=t0)
