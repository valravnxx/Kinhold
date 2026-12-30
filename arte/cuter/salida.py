"""Escribe las piezas en GLB: posición, normal, color, veta (uv), materia y sombra de rincón (oclusión) cocida en cada vértice."""
from piezas import *
import json,struct,subprocess
def sombra(V,N,arbol,dmax,n=40):
    from mathutils import Vector
    r=np.random.default_rng(5);k=np.arange(n)+.5;ph=k*2.399963;z=np.sqrt(1-k/n);q=np.sqrt(k/n);H=np.stack([q*np.cos(ph),q*np.sin(ph),z],1);o=np.ones(len(V));rc=arbol.ray_cast
    u=np.where(abs(N[:,1:2])<.9,A([[0,1.,0]]),A([[1.,0,0]]));X=nz(np.cross(u,N));Y=np.cross(N,X)
    for i in range(len(V)):
        p=Vector(V[i]+N[i]*.006);D=H[:,0:1]*X[i]+H[:,1:2]*Y[i]+H[:,2:]*N[i];s=0.
        for d in D:
            h=rc(p,Vector(d),dmax)[3]
            if h is not None:s+=1-(h/dmax)**.8
        o[i]=1-s/n
    return o
def guarda(T,nombre,ORI={},dmax=1.6,sueltos=(),no_tapa=(),suelo=None,comprime=True):
    import bpy
    from mathutils.bvhtree import BVHTree
    malas=[(p[4],p[0],estanca(p[2])) for p in T.p if estanca(p[2])]
    print('piezas',len(T.p),'triangulos',sum(len(p[2]) for p in T.p),'piezas abiertas',len(malas),malas[:5],flush=True)
    vs=[];fs=[];b0=0
    for p in T.p:
        if p[0] in no_tapa:continue
        vs.append(p[1]+A(ORI.get(p[0],[0,0,0])));fs.append(p[2]+b0);b0+=len(p[1])
    if suelo:vs.append(A(suelo[0]));fs.append(A(suelo[1])+b0)
    ar=BVHTree.FromPolygons(np.concatenate(vs).tolist(),np.concatenate(fs).tolist())
    gr={}
    for g,V,F,k,n,uv,t,se in T.p:
        N=normales(V,F);q=gr.setdefault(g,[[],[],[],[],[]]);q[0].append(V[F].reshape(-1,3));q[1].append(N.reshape(-1,3));lin=np.where(k<=.04045,k/12.92,((k+.055)/1.055)**2.4);q[2].append(np.repeat(lin[None],len(F)*3,0));q[3].append(uv.reshape(-1,2));q[4].append(np.full(len(F)*3,t+se))
    B=b'';acc=[];bv=[];me=[];no=[]
    def mete(a,tipo,ct,tgt,nor=False):
        nonlocal B
        b=a.tobytes();b+=b'\0'*(-len(b)%4);bv.append(dict(buffer=0,byteOffset=len(B),byteLength=len(b),target=tgt));d=dict(bufferView=len(bv)-1,componentType=ct,count=len(a),type=tipo)
        if tipo=='VEC3' and ct==5126:d['min']=a.min(0).tolist();d['max']=a.max(0).tolist()
        if nor:d['normalized']=True
        acc.append(d);B+=b;return len(acc)-1
    for g,(v,n,c,u,m) in gr.items():
        v,n,c,u,m=[np.concatenate(x) for x in(v,n,c,u,m)];k=np.c_[np.round(v*2000),np.round(n*60),np.round(c*255),np.round(u*500),np.round(m*300)].astype(int);_,i,j=np.unique(k,axis=0,return_index=True,return_inverse=True);j=j.reshape(-1)
        v,n,c,u,m=v[i].astype('f4'),n[i],c[i],u[i],m[i]
        kk=np.c_[np.round(v*500),np.round(n*12)].astype(int);_,i2,j2=np.unique(kk,axis=0,return_index=True,return_inverse=True);ao=np.ones(len(i2)) if g in sueltos else sombra(v[i2].astype(float)+A(ORI.get(g,[0,0,0])),nz(n[i2]),ar,dmax);ao=ao[j2.reshape(-1)]
        nb=np.c_[np.round(n*127),np.zeros(len(n))].astype('i1');cb=np.c_[np.round(c*65535),np.full(len(c),65535)].astype('u2')
        t=j.reshape(-1,3);t=t[(t[:,0]!=t[:,1])&(t[:,1]!=t[:,2])&(t[:,0]!=t[:,2])]
        a=dict(POSITION=mete(v,'VEC3',5126,34962),NORMAL=mete(nb,'VEC3',5120,34962,True),COLOR_0=mete(cb,'VEC4',5123,34962,True),TEXCOORD_0=mete(u.astype('f4'),'VEC2',5126,34962),TEXCOORD_1=mete(np.c_[m,ao].astype('f4'),'VEC2',5126,34962));bv[acc[a['NORMAL']]['bufferView']]['byteStride']=4
        me.append(dict(name=g,primitives=[dict(attributes=a,indices=mete(t.reshape(-1).astype('u4'),'SCALAR',5125,34963),material=0)]));no.append(dict(name=g,mesh=len(me)-1,translation=[float(x) for x in ORI.get(g,A([0,0,0]))]));print(' ',g,len(v),'vértices',len(t),'triángulos, rincón medio %.2f'%ao.mean(),flush=True)
    J=json.dumps(dict(asset=dict(version='2.0',generator='kinhold2'),scene=0,scenes=[dict(nodes=list(range(len(no))))],nodes=no,meshes=me,materials=[dict(name='obra',pbrMetallicRoughness=dict(metallicFactor=0,roughnessFactor=.8))],accessors=acc,bufferViews=bv,buffers=[dict(byteLength=len(B))])).encode();J+=b' '*(-len(J)%4)
    open(nombre,'wb').write(struct.pack('<4sII',b'glTF',2,28+len(J)+len(B))+struct.pack('<I4s',len(J),b'JSON')+J+struct.pack('<I4s',len(B),b'BIN\0')+B)
    if comprime:subprocess.run(['/home/claude/herr/node_modules/.bin/gltfpack','-i',nombre,'-o',nombre,'-kn','-km','-kv','-vpf','-vtf','-cc'],check=True)
