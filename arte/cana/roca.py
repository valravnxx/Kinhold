"""La punta de rocas desde la que se pesca: la repisa, el cantil, el fondo con sus piedras, lapas y algas. x a la derecha, y arriba (0, el agua), z hacia tierra.
node arte/cana/terreno.mjs; cd arte/cana; python3 roca.py -> cana_rocas_b.glb y cana_rocas_m_b.glb (sin comprimir) y ../../rec/cana_hondura.bin (la altura del suelo, para andar y para los peces). Tiene que decir «abiertas 0».
Fuera de la repisa, la roca baja hasta el terreno del puerto (terreno.json): ahí manda el del juego."""
import sys,json,struct,math,numpy as np
sys.path.append('../balandra');sys.path.append('../cuter2')
import bpy
from mathutils.bvhtree import BVHTree;from mathutils import Vector
from taller import sombra,abiertas,normales
A=np.asarray;sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def hs(i,j,k,s):
    n=(i*374761393+j*668265263+k*2147483629+s*1274126177)&0xffffffff;n=((n^(n>>13))*1274126177)&0xffffffff;return((n^(n>>16))&0xffffff)/0xffffff
def vn(P,s=0):
    P=A(P,float);I=np.floor(P).astype(np.int64);f=P-I;f=f*f*f*(f*(f*6-15)+10);o=0
    for a in(0,1):
        for b in(0,1):
            for c in(0,1):o=o+hs(I[...,0]+a,I[...,1]+b,I[...,2]+c,s)*(f[...,0] if a else 1-f[...,0])*(f[...,1] if b else 1-f[...,1])*(f[...,2] if c else 1-f[...,2])
    return o*2-1
def fb(P,e,o=4,s=0,g=.5):
    q=0;a=1;t=0
    for k in range(o):q=q+a*vn(A(P)/e*2**k+k*7.3,s+k);t+=a;a*=g
    return q/t
def celdas(P,e,s=0):
    """piedra partida: distancia a los dos centros más cercanos y un número por bloque"""
    Q=A(P)/e;I=np.floor(Q).astype(np.int64);d1=np.full(Q.shape[:-1],9.);d2=d1.copy();idd=d1*0;cen=np.zeros(Q.shape)
    for a in(-1,0,1):
        for b in(-1,0,1):
            for c in(-1,0,1):
                J=I+A([a,b,c]);C=J+np.stack([.15+.7*hs(J[...,0],J[...,1],J[...,2],s+k) for k in(1,2,3)],-1);d=np.linalg.norm(Q-C,axis=-1);m=d<d1;d2=np.where(m,d1,np.minimum(d2,d));idd=np.where(m,hs(J[...,0],J[...,1],J[...,2],s+9),idd);cen=np.where(m[...,None],C,cen);d1=np.where(m,d,d1)
    return d1,d2,idd,cen
def rompe(P,N,k=1.):
    """la talla de la roca: bloques inclinados, grietas entre ellos, capas casi tumbadas y el picado del agua"""
    P=A(P,float);W=P+.22*np.stack([fb(P,1.1,3,s) for s in(3,4,5)],-1);out=0
    for e,am,gr in((1.9,.34,.10),(.72,.13,.055)):
        d1,d2,i,c=celdas(W*A([1,1.5,1]),e,int(e*100));q=(W*A([1,1.5,1])/e-c);inc=(i-.5)*1.5*q[...,0]+(np.modf(i*7.7)[0]-.5)*1.5*q[...,2];out=out+am*((i-.5)*1.1+inc*.55)-gr*sm(.16,.0,d2-d1)
    ca=np.modf((W[...,1]+.16*W[...,0]+.1*W[...,2]+.05*fb(P,.6,2,8))/.27+50)[0];out=out+.055*(sm(0,.55,ca)-sm(.80,1.,ca))*(1-np.abs(N[...,1]))*1.3
    return k*(out+.055*fb(P,.42,4,20,.6)-.030*sm(.25,.75,fb(P,.17,2,31))+.10*fb(P,2.6,2,40))
# ---- la repisa y el fondo: un perfil que se barre a lo largo de la orilla
def borde(x):return-.72-.9*np.maximum(0,np.abs(x+.3)-7.4)**1.15*.42+.16*np.sin(x*.9)*sm(8.5,6,np.abs(x))*.5
def alto(x):return .80-.62*np.exp(-((x-5.25)/.85)**2)+.55*sm(7.6,11,np.abs(x))+.06*np.sin(x*1.3+1)
def tierra(nx=560,x0=-24,x1=24):
    x=np.r_[np.linspace(x0,-9,70)[:-1],np.linspace(-9,9,nx-140+2),np.linspace(9,x1,70)[1:]];f=[]   # (peso hacia fuera, z suelta, y)
    def fila(z,y):f.append((z,y))
    b=borde(x);h=alto(x)
    for t in np.linspace(0,1,30)[:-1]:z=14*(1-t)**1.7+.9;fila(z,np.where(z>2.2,.95+(z-2.2)*.30+.03*(z-2.2)**1.5,.84+.1*(z-.9)))
    for t in np.linspace(0,1,34)[:-1]:z=.9+(b-.9)*t;k=sm(.15,.75,t);fila(z,(.84)*(1-k)+h*k-.06*sm(.85,1,t))
    for t in np.linspace(0,1,44)[:-1]:fila(b-.26*t**.7-.24*t**3,(h-.06)*(1-t)+(-1.25)*t)
    for t in np.linspace(0,1,96)[:-1]:z=b-.50-t*6.9;fila(z,-1.25-1.35*t**.75-.25*t)
    for t in np.linspace(0,1,22):fila(b-7.4-22*t**1.4,-2.85-7.2*t)
    Z=A([q[0]*np.ones(len(x)) for q in f]);Y=A([q[1]*np.ones(len(x)) for q in f]);X=np.repeat(x[None],len(f),0);V=np.stack([X,Y,Z],-1)
    gu=np.gradient(V,axis=1);gv=np.gradient(V,axis=0);N=np.cross(gu,gv);N/=np.linalg.norm(N,axis=-1,keepdims=True);from scipy.ndimage import gaussian_filter as gf;N=np.stack([gf(N[...,k],(2.2,2.2),mode='nearest') for k in range(3)],-1);N/=np.linalg.norm(N,axis=-1,keepdims=True)
    if N[5,5,1]<0:N=-N
    are=sm(.05,.45,fb(V*A([1,0,1]),2.6,3,77)+.25*sm(-2.5,-5,V[...,2]))*sm(-1.6,-1.9,V[...,1]);pisa=sm(1.05,.55,np.abs(V[...,2]-.42))*sm(8,7,np.abs(X))
    k=np.where(V[...,1]>.9,.8,1.)*(1-.88*are)*(1-.84*pisa);R=rompe(V,N);V=V+N*(R*k)[...,None];V[...,1]+=-.12*are+.03*np.sin(X*7+Z*5+2*fb(V,.9,2,5))*are
    return V,are
def esfera(n=5):
    t=(1+5**.5)/2;v=[(-1,t,0),(1,t,0),(-1,-t,0),(1,-t,0),(0,-1,t),(0,1,t),(0,-1,-t),(0,1,-t),(t,0,-1),(t,0,1),(-t,0,-1),(-t,0,1)];f=[(0,11,5),(0,5,1),(0,1,7),(0,7,10),(0,10,11),(1,5,9),(5,11,4),(11,10,2),(10,7,6),(7,1,8),(3,9,4),(3,4,2),(3,2,6),(3,6,8),(3,8,9),(4,9,5),(2,4,11),(6,2,10),(8,6,7),(9,8,1)];v=[A(q,float)/np.linalg.norm(q) for q in v]
    for _ in range(n):
        m={};g=[]
        def me(a,b):
            k=(min(a,b),max(a,b))
            if k not in m:q=v[a]+v[b];v.append(q/np.linalg.norm(q));m[k]=len(v)-1
            return m[k]
        for a,b,c in f:x,y,z=me(a,b),me(b,c),me(c,a);g+=[(a,x,z),(b,y,x),(c,z,y),(x,y,z)]
        f=g
    return A(v),A(f)
E5=esfera(5);E4=esfera(4);E3=esfera(3)
def piedra(c,t,sem,giro=0.,E=E5):
    V,F=E;r=np.random.default_rng(sem);D=V*1.;pl=r.normal(size=(9,3))*A([1,.9,1]);pl/=np.linalg.norm(pl,axis=1,keepdims=True);ds=r.uniform(.62,.92,9)
    k=np.ones(len(V))
    for p,d in zip(pl,ds):q=V@p;k=np.minimum(k,np.where(q>1e-3,d/np.maximum(q,1e-3),9))   # caras partidas
    k=np.minimum(k,1)+.0;V=V*k[:,None]*A(t);a=math.cos(giro);b=math.sin(giro);V=V@A([[a,0,b],[0,1,0],[-b,0,a]]).T+A(c);N=normales_(V,F);V=V+N*(rompe(V+sem*3.1,N)*min(1,.55*min(t)))[:,None];return V,F
def normales_(V,F):
    n=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);N=np.zeros(V.shape)
    for k in range(3):np.add.at(N,F[:,k],n)
    return N/np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-12)
# las dos cuevas: un corro de peñas con un hueco en medio, que se ve desde arriba. Lo oscuro lo pone la tarjeta
CUEVA=[((gx+.74*math.cos(a+.4*k),-1.98+.10*math.sin(a*3+k),-4.05+k_*.66*math.sin(a+.4*k)),(.40+.07*math.cos(a*2+k),.46+.06*math.sin(a*5),.36),40+k*7+n,a) for k,gx in((0,-3.4),(1,2.9)) for k_ in(1,) for n,a in enumerate((.3,1.5,2.7,3.9,5.2))]
PIED=CUEVA+[ ((-7.3,-.35,-4.0),(1.25,1.15,1.05),7,.4),((-8.9,-.3,-5.6),(1.6,1.7,1.3),8,1.4),((-6.6,-1.2,-5.2),(.7,.7,.6),9,.2),((8.6,-.5,-3.9),(1.2,1.3,1.1),10,.9),((9.9,-.3,-6.1),(1.7,1.6,1.5),11,2.2),((.2,-2.35,-4.6),(.75,.55,.6),12,.5),((-1.3,-2.5,-5.6),(.9,.6,.7),13,1.9),((5.2,-2.4,-5.0),(.85,.6,.75),14,.8),((1.1,-2.0,-2.4),(.34,.26,.30),15,.4),((-1.1,-1.75,-2.3),(.30,.26,.28),16,.9),((5.0,-1.9,-3.9),(.40,.30,.34),17,1.4),((-5.2,-2.2,-2.3),(.45,.34,.40),18,2.2),
 ((-9.2,.85,.4),(.8,.75,.7),19,.7),((9.0,.85,.9),(1.0,.9,.8),20,1.2),((-4.9,.78,2.5),(.75,.55,.6),21,.1),((-5.9,.80,2.0),(.42,.34,.40),22,1.7),((3.7,.80,2.6),(.9,.6,.7),23,2.4),((7.2,.88,2.0),(.6,.5,.55),24,1.9),((-12.5,.2,-7.2),(2.6,2.4,2.0),25,.6),((13.2,.1,-7.6),(2.8,2.2,2.3),26,1.3),
 ((-4.1,-.15,4.5),(1.25,.85,1.05),27,.8),((-6.9,-.35,4.1),(1.5,1.15,1.1),28,2.0),((-5.5,-.55,5.9),(.8,.62,.72),29,.3),((-9.9,-.2,2.9),(1.5,1.25,1.3),30,1.1),((-2.7,-.1,3.7),(.62,.5,.55),31,2.6),((3.6,-.25,4.9),(1.15,.9,1.0),32,1.5),((6.1,-.3,4.3),(1.45,1.1,1.2),33,.5),((4.9,-.6,6.3),(.75,.6,.7),34,2.9),((8.7,-.25,3.4),(1.25,1.05,1.0),35,1.9),((11.0,-.1,1.4),(1.6,1.3,1.4),36,.2),((-11.8,-.2,.2),(1.5,1.3,1.5),37,2.4),((8.0,-.7,5.7),(.62,.5,.55),38,1.0),
 ((-2.5,.72,2.35),(.55,.46,.45),39,.4),((-7.7,.70,2.45),(.95,.72,.8),40,2.9),((5.3,.62,2.6),(.62,.5,.55),41,1.3),((8.6,.55,2.5),(.9,.75,.7),42,.1),((2.3,.45,3.0),(.5,.4,.45),43,2.0)]
def lapa(V,N,p,n,r,sem):
    q=np.random.default_rng(sem);u=np.cross(n,[.3,.1,1]);u/=np.linalg.norm(u);w=np.cross(n,u);m=14;e=[[p+(u*math.cos(a)+w*math.sin(a))*r*k*(1+.07*math.cos(a*7+sem))+n*h*r for a in np.arange(m)*2*math.pi/m] for k,h in((1.,-.25),(1.,.02),(.72,.34),(.40,.60),(.14,.72))];b=len(V);V+=[x for l in e for x in l]+[p+n*.74*r,p-n*.25*r];F=[]
    for i in range(4):
        for j in range(m):a,c=b+i*m+j,b+i*m+(j+1)%m;F+=[(a,c,c+m),(a,c+m,a+m)]
    for j in range(m):F+=[(b+4*m+j,b+4*m+(j+1)%m,b+5*m),(b+(j+1)%m,b+j,b+5*m+1)]
    return F
def alga(p,al,sem,an):
    """una cinta cerrada, para mecerla"""
    r=np.random.default_rng(sem);n=9;g=r.uniform(0,6.28);d=A([math.cos(g),0,math.sin(g)]);s=A([-d[2],0,d[0]]);V=[];L=r.uniform(-.25,.25)
    for i in range(n):
        t=i/(n-1);c=A(p)+A([0,al*t,0])+d*(L*al*t*t)+d*.03*math.sin(t*7+sem);a=an*(.55+.45*math.sin(math.pi*min(1,t*.9+.18)))*(1-.75*t**3);e=.0035
        for q,w in((-1,-1),(1,-1),(1,1),(-1,1)):V.append(c+s*a*q*.5+d*e*w)
    F=[]
    for i in range(n-1):
        for j in range(4):a,b=i*4+j,i*4+(j+1)%4;F+=[(a,b,b+4),(a,b+4,a+4)]
    k=(n-1)*4;F+=[(0,2,1),(0,3,2),(k,k+1,k+2),(k,k+2,k+3)];return V,F
def glb(f,piezas):
    B=bytearray();acc=[];bv=[];me=[];no=[]
    def mete(a,tipo,ct,tg,nor=False,st=None):
        b=a.tobytes()
        while len(B)%4:B.append(0)
        d=dict(buffer=0,byteOffset=len(B),byteLength=len(b),target=tg);st and d.update(byteStride=st);bv.append(d);B.extend(b);d=dict(bufferView=len(bv)-1,componentType=ct,count=len(a),type=tipo)
        if tipo=='VEC3' and ct==5126:d.update(min=a.min(0).tolist(),max=a.max(0).tolist())
        nor and d.update(normalized=True);acc.append(d);return len(acc)-1
    for n,(V,F,C) in piezas.items():
        N=normales_(V,F);at=dict(POSITION=mete(V.astype('f4'),'VEC3',5126,34962),NORMAL=mete(np.c_[np.round(N*127),np.zeros(len(N))].astype('i1'),'VEC3',5120,34962,True,4),COLOR_0=mete(np.round(np.clip(C,0,1)*255).astype('u1'),'VEC4',5121,34962,True));me.append(dict(name=n,primitives=[dict(attributes=at,indices=mete(F.reshape(-1).astype('u4'),'SCALAR',5125,34963),material=0)]));no.append(dict(name=n,mesh=len(me)-1))
    J=json.dumps(dict(asset=dict(version='2.0'),scene=0,scenes=[dict(nodes=list(range(len(no))))],nodes=no,meshes=me,materials=[dict(name='roca')],accessors=acc,bufferViews=bv,buffers=[dict(byteLength=len(B))])).encode();J+=b' '*(-len(J)%4)
    while len(B)%4:B.append(0)
    open(f,'wb').write(struct.pack('<4sII',b'glTF',2,28+len(J)+len(B))+struct.pack('<I4s',len(J),b'JSON')+J+struct.pack('<I4s',len(B),b'BIN\0')+bytes(B));print(f,round(len(B)/1e6,1),'MB')
if __name__=='__main__':
    G,are=tierra();TJ=json.load(open('terreno.json'));from scipy.ndimage import map_coordinates as mc;hj=A(TJ['h']).reshape(TJ['nz'],TJ['nx']);X,Z=G[...,0],G[...,2]
    juego=mc(hj,[(Z-TJ['z0'])/TJ['paso'],(X-TJ['x0'])/TJ['paso']],order=1,mode='nearest')
    # por detrás no es un muro: a los lados de la arena la roca baja al agua en rampas rotas, unas más largas que otras
    la=sm(1.3,3.4,np.abs(X));zz=Z+.7*fb(G*A([1,0,1]),1.5,3,71);la1=fb(np.stack([X,X*0,X*0],-1),3.1,2,17);cae=(.86-np.maximum(0,zz-1.5)*(.46-.30*la1)-.30*np.maximum(0,zz-3.6));G[...,1]=np.where(Z>1.5,G[...,1]*(1-la)+np.minimum(G[...,1],cae+.42*(G[...,1]-.95-np.maximum(0,Z-2.2)*.30)+.16*fb(G,.9,3,44))*la,G[...,1]);lar=la*(1.6+3.2*la1)
    on=.9*fb(G*A([1,0,1]),2.3,3,12);w=np.maximum.reduce([sm(9.3,12.2,np.abs(X)+on),sm(1.9,4.7,Z-np.maximum(0,lar+1.2*la)+on*.7),sm(-9.5,-13.,Z+on)]);bajo=np.where(w>.97,.16,0.)   # donde ya manda el terreno del juego, un palmo por debajo
    G[...,1]=G[...,1]*(1-w)+(juego-bajo*sm(.97,1.,w)*1.)*w+.16*w*(1-w)*4*fb(G,.8,3,33)*1.;are=np.maximum(are,sm(.6,.95,w)*sm(-.2,-1.,G[...,1]));G[...,1]-=.14*sm(.985,1.,w);n,m=G.shape[:2];V=G.reshape(-1,3);q=lambda i,j:i*m+j;F=[]
    i,j=np.meshgrid(np.arange(n-1),np.arange(m-1),indexing='ij');a,b,c,d=q(i,j),q(i+1,j),q(i+1,j+1),q(i,j+1);F=np.concatenate([np.stack([a,b,c],-1).reshape(-1,3),np.stack([a,c,d],-1).reshape(-1,3)])
    if normales_(V,F)[:,1].mean()<0:F=F[:,::-1]
    # por debajo, cerrado: una tapa que cuelga del borde
    bo=[q(0,k) for k in range(m)]+[q(k,m-1) for k in range(1,n)]+[q(n-1,k) for k in range(m-2,-1,-1)]+[q(k,0) for k in range(n-2,0,-1)];e={tuple(x) for x in np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]).tolist()};b0=len(V);P=V[bo].copy();P[:,1]=-13;V=np.r_[V,P,[[0,-13.5,0]]];L=len(bo);T=[]
    for k in range(L):
        u,v=bo[k],bo[(k+1)%L];U,W=b0+k,b0+(k+1)%L;t=[(v,u,U),(v,U,W),(b0+L,W,U)];T+=t if (u,v) in e else [x[::-1] for x in t]
    F=np.r_[F,T];Kt=np.r_[are.reshape(-1),np.zeros(L+1)]
    Vp=[];Fp=[];b=0
    bs=BVHTree.FromPolygons(V.tolist(),F.tolist())
    for c,t,s,g in PIED:
        v,f=piedra(c,t,s,g,E5 if max(t)>.5 else E4)
        # fuera del agua y por detrás, la que apenas asoma parece una laja suelta
        fu=[p for p in v[::7] if (h:=bs.ray_cast(Vector((p[0],8,p[2])),Vector((0,-1,0)),30)[0]) is not None and p[1]>h[1]+.02];sale=len(fu)/len(v[::7]);print('  peña',s,'asoma %.2f'%sale)
        if c[2]>1.2 and sale<.2:continue
        Vp.append(v);Fp.append(f+b);b+=len(v)
    Vp=np.concatenate(Vp);Fp=np.concatenate(Fp);ar=BVHTree.FromPolygons(np.r_[V,Vp].tolist(),np.r_[F,Fp+len(V)].tolist())
    # lapas en la línea del agua, y algas en la piedra de abajo
    r=np.random.default_rng(1710);Vl=[];Fl=[];k=0;dirs=Vector((0,-1,0));La=[]
    while k<260:
        x=r.uniform(-8.5,8.5);y=r.uniform(-.12,.34)*1.;h=ar.ray_cast(Vector((x,y,-3.)),Vector((0,0,1)),4)
        if h[0] is None or h[1].z>-.2 :continue
        gr=fb(A([[x,y,0]]),.9,2,61)[0]
        if gr<-.05:continue
        nn=A(h[1]);Fl+=lapa(Vl,None,A(h[0]),nn,r.uniform(.014,.034),k);k+=1
    Va=[];Fa=[];Ca=[];k=0;b=0
    while k<330:
        x,z=r.uniform(-9,9),r.uniform(-7.2,-1.2);h=ar.ray_cast(Vector((x,-.25,z)),dirs,9)
        if h[0] is None or h[0].y>-.55 or h[1].y<.35 or fb(A([[x,0,z]]),1.5,2,90)[0]<.06 or min(math.hypot(x+3.4,z+4.05),math.hypot(x-2.9,z+4.05))<.62:continue
        for w in range(3):
            al=min(-h[0].y-.14,r.uniform(.18,.52));v,f=alga(A(h[0])+A([r.normal()*.05,-.02,r.normal()*.05]),al,k*7+w,r.uniform(.025,.05));Va+=v;Fa+=[tuple(i+b for i in t) for t in f];b+=len(v);tn=r.uniform(.3,1);Ca+=[(q//4/8,tn,r.uniform(0,1) if False else (k%17)/17,1) for q in range(len(v))]
        k+=1
    print('triángulos',len(F),len(Fp),len(Fl),len(Fa),'abiertas',abiertas(F),abiertas(Fp),abiertas(A(Fl)),abiertas(A(Fa)),flush=True)
    def col(V,F,k):N=normales_(V,F);o=sombra(V,N,ar,1.1,28);return np.c_[o,.5+.5*fb(V,1.7,3,55),k,np.ones(len(V))]
    Vl=A(Vl);Fl=A(Fl);Cs=col(V,F,Kt);Cp=col(Vp,Fp,np.zeros(len(Vp)))
    from scipy.spatial import cKDTree
    def menos(V,F,C,k):
        bpy.ops.wm.read_factory_settings(use_empty=True);me=bpy.data.meshes.new('m');me.from_pydata(V.tolist(),[],F.tolist());o=bpy.data.objects.new('m',me);bpy.context.scene.collection.objects.link(o);d=o.modifiers.new('d','DECIMATE');d.ratio=k;e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh()
        v=np.zeros(len(e.vertices)*3);e.vertices.foreach_get('co',v);v=v.reshape(-1,3);f=A([list(q.vertices) for q in e.polygons]);_,w=cKDTree(V).query(v);print('  menos',len(f),'abiertas',abiertas(f));return v,f,C[w]
    for n,k in(('',.34),('_m',.13)):
        m=slice(None) if not n else slice(0,len(Fa)*3//5//1)
        glb(f'cana_rocas{n}_b.glb',dict(suelo=menos(V,F,Cs,k),piedras=menos(Vp,Fp,Cp,k*.52),lapas=(Vl,Fl,np.c_[np.ones(len(Vl)),r.uniform(0,1,len(Vl)),np.zeros(len(Vl)),np.ones(len(Vl))]),algas=(A(Va),A(Fa),A(Ca,float))))
    # la altura, de 0,2 en 0,2 m: de x=-12 a 12 y de z=-12 a 4
    xs=np.arange(-12,12.01,.2);zs=np.arange(-12,4.01,.2);H=A([[ar.ray_cast(Vector((x,6,z)),dirs,30)[0].y for x in xs] for z in zs]);np.round(H*1000).astype('<i2').tofile('../../rec/cana_hondura.bin')
    # y detrás, la franja que se pisa, de 5 en 5 cm: los pies apoyan de verdad
    xs=np.arange(-7,7.01,.05);z2=np.arange(-.8,1.61,.05);h2=A([[ar.ray_cast(Vector((x,6,z)),dirs,30)[0].y for x in xs] for z in z2]);open('../../rec/cana_hondura.bin','ab').write(np.round(h2*1000).astype('<i2').tobytes());print('fina',h2.shape)
    print('hondura',H.shape,'repisa',H[zs.searchsorted(.1)][[30,45,60,75,86]].round(2),'fondo z-3',H[zs.searchsorted(-3)][::12].round(2))
