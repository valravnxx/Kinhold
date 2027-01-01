"""Taller del barco: las piezas del taller del pueblo (cantos matados, todo cerrado) con los materiales del barco. x babor, y arriba, z proa; y=0 es el agua."""
import sys,json,struct,subprocess,math;sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import taller as TL
from taller import *
from forma import *
CAPA=dict(roble=0,cubierta=1,pintada=2,brea=3,hierro=4,bronce=5,cabo=6,lona=7,lana=8,ladrillo=9,liso=10,cobre=11,vidrio=12,luz=13)
ES=dict(roble=.75,cubierta=.75,pintada=1.05,brea=1.5,hierro=.55,bronce=.4,cabo=1.,lona=1.1,lana=.45,ladrillo=.72,liso=.9,cobre=.5,vidrio=1.,luz=1.)
def lin(h):h=[int(h[i:i+2],16)/255 for i in(1,3,5)];return A([c/12.92 if c<=.04045 else((c+.055)/1.055)**2.4 for c in h])
K={k:lin(v) for k,v in dict(brasa='#b83e12',roble='#7a5232',roble2='#5d3d25',claro='#a67c50',oscura='#4a3020',cub='#bd9668',cub2='#a48a66',forro='#8a6440',costilla='#775233',casco='#ad6c3a',fondo='#b9ab86',brea='#2a241f',cinta='#1c1d20',ocre='#b4853a',amura='#24333f',dentro='#8c3a2f',regala='#7e5230',palo='#b07c45',hierro='#3a3b40',hierro2='#5a5a5e',bronce='#b0853c',cabo='#bfa370',cabo2='#a58a58',alq='#352a21',lona='#d9ccb0',lona2='#cbbb99',papel='#d9c79a',rojo='#8c3026',azul='#34506a',verde='#3f5a45',crema='#d6cbb2',cuero='#5a3520',loza='#d8d2c2',cera='#e0cfa0',cobre='#96654a',plomo='#7d8085',negro='#17171a',blanco='#d8d4c8',teja='#a4624a').items()}
# las zonas que puede pintar el dueño de un cúter (src/logica/pintado.js, mismo orden). Van en el alfa del color: 1 - zona/16
ZONA=dict(costado=1,franja=2,amura=3,dentro=4,portas=5,popa=6,regala=7);ZCOL=dict(casco='costado',ocre='franja',amura='amura',dentro='dentro',rojo='portas',crema='portas',regala='regala')
class Barco:
    zona=None   # 'popa' o 'portas' mientras se hacen sus piezas: sus colores son los mismos que los del costado. '=franja': esa, sea cual sea el color
    def __init__(s,sem=1710):s.T=Taller(sem);s.p=[];s.r=np.random.default_rng(sem);s.pila=[(np.zeros(3),np.eye(3))];s.malas=[];s.g='casco'
    def en(s,o=(0,0,0),R=None,ry=0.):
        class C:
            def __enter__(c):O,Q=s.pila[-1];s.pila.append((O+Q@A(o,float),Q@(rot(0,ry,0) if R is None else R)));return s
            def __exit__(c,*a):s.pila.pop()
        return C()
    def grupo(s,g):
        class C:
            def __enter__(c):c.a=s.g;s.g=g
            def __exit__(c,*a):s.g=c.a
        return C()
    def __call__(s,m,mat,col='roble',var=.06,e=1.,soga=0.):
        zn=0
        if LISO and s.g in('casco','lejos') and mat in('roble','pintada') and isinstance(col,str):zn=ZONA.get(s.zona[1:] if (s.zona or '')[:1]=='=' else 'popa' if s.zona=='popa' and col=='ocre' else 'portas' if s.zona=='portas' and col in('amura','rojo','regala') else ZCOL.get(col),0)
        if LISO and mat=='pintada':mat='roble';col=dict(ocre='claro',amura='casco',dentro='forro',rojo='costilla',crema='claro').get(col,col)   # sin pintar: la madera tal cual
        O,R=s.pila[-1];V=m.V@R.T+O;F=m.F;U=m.U*1.;a,b,c=V[F[:,0]],V[F[:,1]],V[F[:,2]]
        if np.einsum('ij,ij->i',a-V.mean(0),np.cross(b-a,c-a)).sum()<0:F=F[:,::-1];U=U[:,::-1]
        n=abiertas(F)
        if n:s.malas.append((s.g,mat,n))
        k=((K[col] if col[0]!='#' else lin(col)) if isinstance(col,str) else A(col,float))*(1+s.r.uniform(-var,var))*(1+s.r.uniform(-var,var,3)*.3)
        if soga:U=np.stack([U[...,0]/(2*PI*soga),U[...,1]/(7*soga)],-1)
        else:U=U/A([ES[mat],ES[mat]*(2. if mat in('roble','cubierta','pintada','brea') else 1.)])/e+(s.r.uniform(0,1,2) if mat!='ladrillo' else 0)
        s.p.append((s.g,mat,V,F,U,np.r_[np.clip(k,0,1),1-zn/16],s.r.uniform(.05,.95)));return m
def soga(P,pts,r=.012,col='cabo',n=None,m=7,suave_=True):
    """cabo de tres cordones por unos puntos"""
    pts=A(pts,float);L=np.linalg.norm(np.diff(pts,axis=0),axis=1).sum();q=curva(pts,n or max(4,min(90,int(L/max(.06,r*5))+2))) if suave_ and len(pts)>2 else (pts if len(pts)>2 else np.linspace(pts[0],pts[1],n or 2));P(tubo(q,r,m,arr=(.31,.77,.55)),'cabo',col,.05,soga=r)
def anillo(pf,n=24):
    """cincho hueco: el perfil [(radio, alto)…] cierra sobre sí mismo"""
    a=-np.arange(n)*2*PI/n;return cose([[(r*math.cos(p),y,r*math.sin(p)) for r,y in pf[::-1]] for p in a],True)
def espejo(P,f):
    """lo mismo en las dos bandas: f(s) con s=1 babor, -1 estribor"""
    for s in(1,-1):f(s)
def mir(m,s):
    if s>0:return m
    return Malla(m.V*A([-1,1,1]),m.F[:,::-1],m.U[:,::-1])
def saca_barco(P,f,ORI={},dm=1.6,suelto=(),n=36,ao=True):
    import bpy;from mathutils.bvhtree import BVHTree
    print('piezas',len(P.p),'triángulos',sum(len(p[3]) for p in P.p),'abiertas',len(P.malas),P.malas[:6],flush=True);vs=[];fs=[];b=0
    for g,mt,V,F,U,t,se in P.p:
        if g in suelto or mt in('vidrio',):continue
        vs.append(V);fs.append(F+b);b+=len(V)
    ar=BVHTree.FromPolygons(np.concatenate(vs).tolist(),np.concatenate(fs).tolist());gr={}
    for g,mt,V,F,U,t,se in P.p:N=normales(V,F,50);q=gr.setdefault(g,[[],[],[],[],[]]);k=len(F)*3;q[0].append(V[F].reshape(-1,3));q[1].append(N.reshape(-1,3));q[2].append(U.reshape(-1,2));q[3].append(np.repeat(t[None],k,0));q[4].append(np.full(k,CAPA[mt]+se))
    B=bytearray();acc=[];bv=[];me=[];no=[]
    def mete(a,tipo,ct,tg,nor=False,st=None):
        b=a.tobytes()
        while len(B)%4:B.append(0)
        d=dict(buffer=0,byteOffset=len(B),byteLength=len(b),target=tg);st and d.update(byteStride=st);bv.append(d);B.extend(b);d=dict(bufferView=len(bv)-1,componentType=ct,count=len(a),type=tipo)
        if tipo=='VEC3' and ct==5126:d.update(min=a.min(0).tolist(),max=a.max(0).tolist())
        nor and d.update(normalized=True);acc.append(d);return len(acc)-1
    for g,q in gr.items():
        v,n_,u,c,m=[np.concatenate(x) for x in q];k=np.c_[np.round(v*3000),np.round(n_*40),np.round(u*600),np.round(c*400),np.round(m*300)].astype(np.int64);_,i,j=np.unique(k,axis=0,return_index=True,return_inverse=True);j=j.reshape(-1);v,n_,u,c,m=v[i],n_[i],u[i],c[i],m[i]
        if ao:kk=np.c_[np.round(v*500),np.round(n_*5)].astype(np.int64);_,i2,j2=np.unique(kk,axis=0,return_index=True,return_inverse=True);o=np.clip(sombra(v[i2],nz(n_[i2]),ar,dm,n if g not in suelto else 20),.05,1)[j2.reshape(-1)]
        else:o=np.ones(len(v))
        t=j.reshape(-1,3);t=t[(t[:,0]!=t[:,1])&(t[:,1]!=t[:,2])&(t[:,0]!=t[:,2])];or_=A(ORI.get(g,(0,0,0)),float)
        at=dict(POSITION=mete((v-or_).astype('f4'),'VEC3',5126,34962),NORMAL=mete(np.c_[np.round(n_*127),np.zeros(len(n_))].astype('i1'),'VEC3',5120,34962,True,4),COLOR_0=mete(np.round(c*65535).astype('u2'),'VEC4',5123,34962,True),TEXCOORD_0=mete(u.astype('f4'),'VEC2',5126,34962),TEXCOORD_1=mete(np.c_[m,o].astype('f4'),'VEC2',5126,34962))
        me.append(dict(name=g,primitives=[dict(attributes=at,indices=mete(t.reshape(-1).astype('u4'),'SCALAR',5125,34963),material=0)]));no.append(dict(name=g,mesh=len(me)-1,translation=[float(x) for x in or_]));print('  ',g,len(t),'triángulos; rincón %.2f'%o.mean(),flush=True)
    J=json.dumps(dict(asset=dict(version='2.0',generator='kinhold2 barco'),scene=0,scenes=[dict(nodes=list(range(len(no))))],nodes=no,meshes=me,materials=[dict(name='obra')],accessors=acc,bufferViews=bv,buffers=[dict(byteLength=len(B))])).encode();J+=b' '*(-len(J)%4)
    while len(B)%4:B.append(0)
    open(f,'wb').write(struct.pack('<4sII',b'glTF',2,28+len(J)+len(B))+struct.pack('<I4s',len(J),b'JSON')+J+struct.pack('<I4s',len(B),b'BIN\0')+bytes(B));print(f,round(len(B)/1e6,1),'MB',flush=True)
