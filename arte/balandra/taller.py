"""Taller de modelado del pueblo. x derecha, y arriba, z hacia la calle (metros). Cada pieza es un volumen cerrado con cantos matados, su veta y su tono."""
import numpy as np,json,struct,math
A=np.asarray;PI=math.pi
def nz(v):v=A(v,float);return v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-12)
def rot(ax=0,ay=0,az=0):
    c,s=math.cos,math.sin;X=A([[1,0,0],[0,c(ax),-s(ax)],[0,s(ax),c(ax)]]);Y=A([[c(ay),0,s(ay)],[0,1,0],[-s(ay),0,c(ay)]]);Z=A([[c(az),-s(az),0],[s(az),c(az),0],[0,0,1]]);return Y@X@Z
ESC=dict(arena=2.6,hierba=2.2,roca=2.6,hoja=.4,tierra=2.4,masa=.5,estano=.5,lana=.45,cal=1.9,piedra=1.05,tea=.62,tabla=.7,verde=.7,azul=.7,almagre=.7,barro=.9,hierro=.5,lona=.55,esparto=.45,loza=.6,cobre=.55,mamposteria=2.2,vidrio=1,llama=1,liso=1,suelo=.9)
class Malla:
    """V vértices, F triángulos, U uv por esquina (metros; v = por donde corre la veta)"""
    def __init__(s,V,F,U):s.V=A(V,float);s.F=A(F,int);s.U=A(U,float)
    def en(s,o=(0,0,0),R=None,e=1.):V=s.V*e;return Malla((V@A(R).T if R is not None else V)+A(o,float),s.F,s.U*(np.mean(e) if np.ndim(e) else e))
def cose(P,cu=False,tapas=True,U=None):
    """filas P[i][j] cerradas en j; cu: cierra también en i"""
    P=A(P,float);n,m=P.shape[:2];ce=P.mean(1);dl=np.linalg.norm(np.diff(np.r_[ce,ce[:1]],axis=0),axis=1);rad=np.linalg.norm(np.diff(P,axis=0),axis=2).mean(1);dl[:-1]=np.maximum(dl[:-1],rad);L=np.r_[0,np.cumsum(dl)];pe=np.linalg.norm(np.roll(P,-1,1)-P,axis=2).mean(0);W=np.r_[0,np.cumsum(pe)]
    I=np.arange(n if cu else n-1);J=np.arange(m);i,j=[q.reshape(-1) for q in np.meshgrid(I,J,indexing='ij')];i1=(i+1)%n;j1=(j+1)%m;a,b,c,d=i*m+j,i*m+j1,i1*m+j1,i1*m+j
    F=np.stack([np.stack([a,b,c],1),np.stack([a,c,d],1)],1).reshape(-1,3);ua,ub,uc,ud=[np.stack([W[x],L[y]],1) for x,y in((j,i),(j+1,i),(j+1,i+1),(j,i+1))];UV=np.stack([np.stack([ua,ub,uc],1),np.stack([ua,uc,ud],1)],1).reshape(-1,3,2);V=P.reshape(-1,3)
    if tapas and not cu:
        FF=[F];UU=[UV]
        for k,fl in((0,1),(n-1,0)):
            q=P[k];c_=q.mean(0);n_=len(V);V=np.r_[V,c_[None]];ed=np.roll(q,-1,0)-q;ln=np.linalg.norm(ed,axis=1);t=nz(ed[ln.argmax()]) if ln.max()>1e-9 else A([1.,0,0]);nn=np.cross(q[1]-c_,q[m//3+1]-c_);nn=nz(nn) if np.linalg.norm(nn)>1e-12 else A([0,1,0]);b_=np.cross(nn,t);uv=np.stack([(q-c_)@b_,(q-c_)@t],1);x=J;y=(J+1)%m;base=k*m
            f=np.stack([np.full(m,n_),base+(y if fl else x),base+(x if fl else y)],1);u=np.stack([np.zeros((m,2)),uv[y if fl else x],uv[x if fl else y]],1);FF.append(f);UU.append(u)
        F=np.concatenate(FF);UV=np.concatenate(UU)
    return Malla(V,F,UV)
def redondo(a,b,r=.008,n=1):
    """rectángulo a×b con las esquinas matadas en n tramos"""
    r=min(r,a*.45,b*.45);o=[]
    for sx,sy,g in((1,1,0),(-1,1,1),(-1,-1,2),(1,-1,3)):
        for k in range(n+1):t=(g+k/n)*PI/2;o.append((sx*(a/2-r)+r*math.cos(t),sy*(b/2-r)+r*math.sin(t)))
    return A(o)
def caja(c,t,R=None,b=.008,eje=None,n=1,tr=None):
    """bloque con todos los cantos matados; la veta va por su lado más largo (o por eje)"""
    t=A(t,float);e=int(np.argmax(t)) if eje is None else eje;i,j=[(1,2),(2,0),(0,1)][e];b=min(b,t.min()*.45);p=redondo(t[i],t[j],b,n);q=redondo(t[i]-2*b,t[j]-2*b,b*.4,n);S=[]
    me=[] if not tr else [(h,p) for h in np.linspace(-t[e]/2+b,t[e]/2-b,max(1,int(t[e]/tr))+1)[1:-1]]
    for h,pp in((-t[e]/2,q),(-t[e]/2+b,p),*me,(t[e]/2-b,p),(t[e]/2,q)):
        r=np.zeros((len(p),3));r[:,i]=pp[:,0];r[:,j]=pp[:,1];r[:,e]=h;S.append(r)
    return cose(S).en(c,R)
def marco(P,arr=(0,1,0)):
    P=A(P,float);T=nz(np.gradient(P,axis=0));u=A(arr,float);u=np.where(np.abs(T@u)[:,None]>.96,A([0,0,1.]),u);X=nz(np.cross(u,T));return X,np.cross(T,X)
def barre(P,perf,arr=(0,1,0),esc=None):
    """lleva un perfil cerrado por un camino; esc: tamaño en cada punto"""
    P=A(P,float);X,Y=marco(P,arr);p=A(perf,float);e=np.ones(len(P)) if esc is None else np.broadcast_to(A(esc,float),(len(P),));return cose(P[:,None]+(X[:,None]*p[None,:,:1]+Y[:,None]*p[None,:,1:])*e[:,None,None])
def tubo(P,r,n=9,arr=(0,1,0)):t=np.arange(n)*2*PI/n;P=A(P,float);r=np.broadcast_to(A(r,float),(len(P),));return barre(P,np.stack([np.cos(t),np.sin(t)],1),arr,r)
def curva(P,n=14):
    from scipy.interpolate import CubicSpline as C;P=A(P,float);d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];return C(d,P)(np.linspace(0,d[-1],n))
def torno(pf,n=18,ov=1.):
    """revolución: pf=[(radio, altura)…]"""
    t=-np.arange(n)*2*PI/n;return cose([np.stack([max(r,1e-4)*np.cos(t),np.full(n,float(y)),max(r,1e-4)*np.sin(t)*ov],1) for r,y in pf])
def suave(pf,k=3):
    from scipy.interpolate import PchipInterpolator as C;p=A(pf,float);d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];return C(d,p)(np.interp(np.linspace(0,len(p)-1,(len(p)-1)*k+1),np.arange(len(p)),d))
def aro(R0,r,n=24,m=7):a=-np.arange(n)*2*PI/n;b=np.arange(m)*2*PI/m;return cose([[((R0+r*math.cos(q))*math.cos(p),r*math.sin(q),(R0+r*math.cos(q))*math.sin(p)) for q in b] for p in a],True)
def lamina(G,e,uv=None):
    """hoja G[i][j] con grosor e hacia su revés"""
    G=A(G,float);n,m=G.shape[:2];gu=np.gradient(G,axis=0) if n>1 else 0;gv=np.gradient(G,axis=1);N=nz(np.cross(gv,gu));B=G-N*e;V=np.r_[G.reshape(-1,3),B.reshape(-1,3)];k=n*m;F=[];U=[];du=np.r_[0,np.cumsum(np.linalg.norm(np.diff(G,axis=1),axis=2).mean(0))];dv=np.r_[0,np.cumsum(np.linalg.norm(np.diff(G,axis=0),axis=2).mean(1))];u=np.stack(np.meshgrid(du,dv),-1).reshape(-1,2);u=np.r_[u,u+e]
    q=lambda i,j:i*m+j
    for i in range(n-1):
        for j in range(m-1):w,x,y,z=q(i,j),q(i,j+1),q(i+1,j+1),q(i+1,j);F+=[(w,x,y),(w,y,z),(k+w,k+y,k+x),(k+w,k+z,k+y)]
    bo=[q(0,j) for j in range(m)]+[q(i,m-1) for i in range(1,n)]+[q(n-1,j) for j in range(m-2,-1,-1)]+[q(i,0) for i in range(n-2,0,-1)]
    for a,b in zip(bo,bo[1:]+bo[:1]):F+=[(b,a,k+a),(b,k+a,k+b)]
    F=A(F);return Malla(V,F,u[F])
def junta(L):
    V=[];F=[];U=[];b=0
    for m in L:V.append(m.V);F.append(m.F+b);U.append(m.U);b+=len(m.V)
    return Malla(np.concatenate(V),np.concatenate(F),np.concatenate(U))
def abiertas(F,V=None):
    e=np.sort(np.r_[F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]],1);_,c=np.unique(e,axis=0,return_counts=True);return int((c!=2).sum())
def normales(V,F,ang=62):
    a,b,c=V[F[:,0]],V[F[:,1]],V[F[:,2]];g=np.cross(b-a,c-a);ar=np.linalg.norm(g,axis=1,keepdims=True);u=g/np.maximum(ar,1e-14);w=u*ar**1.15;cs=math.cos(math.radians(ang));ic=F.reshape(-1);fc=np.repeat(np.arange(len(F)),3);o=np.argsort(ic,kind='stable');ini=np.searchsorted(ic[o],np.arange(len(V)+1));cu=np.diff(ini);out=np.zeros((len(ic),3))
    for d in range(cu.max()):k=ini[ic]+d;ok=d<cu[ic];f2=fc[o[np.minimum(k,len(o)-1)]];ok&=np.einsum('ij,ij->i',u[fc],u[f2])>cs;out+=np.where(ok[:,None],w[f2],0)
    return nz(out).reshape(-1,3,3)
class Taller:
    def __init__(s,sem=1):s.p=[];s.r=np.random.default_rng(sem);s.cho=[];s.luces=[];s.malas=0;s.pila=[(np.zeros(3),np.eye(3))];s.g='obra'
    # ---- sitio donde se trabaja
    def sitio(s,o,ry=0.,R=None):
        class C:
            def __enter__(c):O,Q=s.pila[-1];s.pila.append((O+Q@A(o,float),Q@(rot(0,ry,0) if R is None else R)));return s
            def __exit__(c,*a):s.pila.pop()
        return C()
    def grupo(s,g):
        class C:
            def __enter__(c):c.a=s.g;s.g=g
            def __exit__(c,*a):s.g=c.a
        return C()
    def pon(s,m,mat,tono=1.,var=.06,col=None):
        """tono: más claro u oscuro; col: tinte rgb"""
        O,R=s.pila[-1];V=m.V@R.T+O;F=m.F;U=m.U;a,b,c=V[F[:,0]],V[F[:,1]],V[F[:,2]];vol=np.einsum('ij,ij->i',a-V.mean(0),np.cross(b-a,c-a)).sum()
        if vol<0:F=F[:,::-1];U=U[:,::-1]
        s.malas+=abiertas(F)>0;k=tono*(1+s.r.uniform(-var,var));t=np.ones(3)*k*(1+s.r.uniform(-var,var,3)*.35)*(A(col) if col is not None else 1.);s.p.append((s.g,mat,V,F,U/ESC[mat]+s.r.uniform(0,1,2),np.clip(t,0,1.6)));return m
    def choca(s,x,z,w,d,ry=0.,y0=0.,y1=2.):O,R=s.pila[-1];p=O+R@A([x,0,z]);a=math.atan2(R[0,2],R[0,0]);s.cho.append([round(float(v),3) for v in(p[0],p[2],w/2,d/2,a+ry,p[1]+y0,p[1]+y1)])
    def luz(s,p,f=1.):O,R=s.pila[-1];q=O+R@A(p,float);s.luces.append([round(float(v),3) for v in q]+[f])
def sombra(V,N,arb,dm,n=36):
    from mathutils import Vector
    k=np.arange(n)+.5;ph=k*2.399963;z=np.sqrt(1-k/n);q=np.sqrt(k/n);H=np.stack([q*np.cos(ph),q*np.sin(ph),z],1);u=np.where(np.abs(N[:,1:2])<.9,A([[0,1.,0]]),A([[1.,0,0]]));X=nz(np.cross(u,N));Y=np.cross(N,X);o=np.ones(len(V));rc=arb.ray_cast
    for i in range(len(V)):
        p=Vector(V[i]+N[i]*.006);D=H[:,0:1]*X[i]+H[:,1:2]*Y[i]+H[:,2:]*N[i];s=0.
        for d in D:
            h=rc(p,Vector(d),dm)[3]
            if h is not None:s+=1-(h/dm)**.7
        o[i]=1-s/n
    return o
def saca(T,f,dm=1.5,ORI={},suelo=True,sin=()):
    """GLB: una malla por grupo y material; en el color, el tono por la sombra de rincón"""
    import bpy;from mathutils.bvhtree import BVHTree
    print('piezas',len(T.p),'triángulos',sum(len(p[3]) for p in T.p),'piezas abiertas',T.malas,flush=True);vs=[];fs=[];b=0
    for g,mt,V,F,U,t in T.p:
        if g in sin:continue
        vs.append(V);fs.append(F+b);b+=len(V)
    if isinstance(suelo,tuple):vs.append(suelo[0]);fs.append(suelo[1]+b)
    elif suelo:vs.append(A([[-60,-.02,-60],[60,-.02,-60],[60,-.02,60],[-60,-.02,60]]));fs.append(A([[0,2,1],[0,3,2]])+b)
    ar=BVHTree.FromPolygons(np.concatenate(vs).tolist(),np.concatenate(fs).tolist());gr={}
    for g,mt,V,F,U,t in T.p:q=gr.setdefault((g,mt),[[],[],[],[]]);N=normales(V,F);q[0].append(V[F].reshape(-1,3));q[1].append(N.reshape(-1,3));q[2].append(U.reshape(-1,2));q[3].append(np.repeat(t[None],len(F)*3,0))
    B=bytearray();acc=[];bv=[];me=[];no=[];mats=sorted({m for _,m in gr});hj={}
    def mete(a,tipo,ct,tg,nor=False,st=None):
        b=a.tobytes()
        while len(B)%4:B.append(0)
        d=dict(buffer=0,byteOffset=len(B),byteLength=len(b),target=tg);st and d.update(byteStride=st);bv.append(d);B.extend(b);d=dict(bufferView=len(bv)-1,componentType=ct,count=len(a),type=tipo)
        if tipo=='VEC3' and ct==5126:d.update(min=a.min(0).tolist(),max=a.max(0).tolist())
        nor and d.update(normalized=True);acc.append(d);return len(acc)-1
    for (g,mt),q in gr.items():
        v,n,u,c=[np.concatenate(x) for x in q];k=np.c_[np.round(v*3000),np.round(n*50),np.round(u*800),np.round(c*100)].astype(np.int64);_,i,j=np.unique(k,axis=0,return_index=True,return_inverse=True);j=j.reshape(-1);v,n,u,c=v[i],n[i],u[i],c[i];kk=np.c_[np.round(v*600),np.round(n*6)].astype(np.int64);_,i2,j2=np.unique(kk,axis=0,return_index=True,return_inverse=True)
        ao=np.ones(len(i2)) if mt in('llama','vidrio') else sombra(v[i2],nz(n[i2]),ar,dm);ao=np.clip(ao,.12,1)[j2.reshape(-1)];o=A(ORI.get(g,(0,0,0)),float);cc=np.c_[np.clip(c/1.6,0,1),ao];t=j.reshape(-1,3);t=t[(t[:,0]!=t[:,1])&(t[:,1]!=t[:,2])&(t[:,0]!=t[:,2])]
        at=dict(POSITION=mete((v-o).astype('f4'),'VEC3',5126,34962),NORMAL=mete(np.c_[np.round(n*127),np.zeros(len(n))].astype('i1'),'VEC3',5120,34962,True,4),TEXCOORD_0=mete(u.astype('f4'),'VEC2',5126,34962),COLOR_0=mete(np.round(cc*255).astype('u1'),'VEC4',5121,34962,True));hj.setdefault(g,[]).append(dict(attributes=at,indices=mete(t.reshape(-1).astype('u4'),'SCALAR',5125,34963),material=mats.index(mt)))
    for g,pr in hj.items():me.append(dict(name=g,primitives=pr));no.append(dict(name=g,mesh=len(me)-1,translation=[float(x) for x in ORI.get(g,(0,0,0))]))
    J=json.dumps(dict(asset=dict(version='2.0',generator='kinhold2 pueblo'),scene=0,scenes=[dict(nodes=list(range(len(no))))],nodes=no,meshes=me,materials=[dict(name=m) for m in mats],accessors=acc,bufferViews=bv,buffers=[dict(byteLength=len(B))])).encode();J+=b' '*(-len(J)%4)
    while len(B)%4:B.append(0)
    open(f,'wb').write(struct.pack('<4sII',b'glTF',2,28+len(J)+len(B))+struct.pack('<I4s',len(J),b'JSON')+J+struct.pack('<I4s',len(B),b'BIN\0')+bytes(B));print(f,round(len(B)/1e6,1),'MB',{g:sum(acc[p['indices']]['count']//3 for p in q) for g,q in hj.items()},flush=True)
