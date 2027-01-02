import struct,json,numpy as np
T={5120:np.int8,5121:np.uint8,5122:np.int16,5123:np.uint16,5125:np.uint32,5126:np.float32};K={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}
def lee(f):
    b=open(f,'rb').read();n=struct.unpack('<I',b[12:16])[0];j=json.loads(b[20:20+n]);B=b[28+n:]
    def acc(i):
        a=j['accessors'][i];v=j['bufferViews'][a['bufferView']];t=T[a['componentType']];k=K[a['type']];o=v.get('byteOffset',0)+a.get('byteOffset',0);s=v.get('byteStride',0);z=np.dtype(t).itemsize*k
        if s and s!=z:r=np.lib.stride_tricks.as_strided(np.frombuffer(B,np.uint8,offset=o)[:],(a['count'],z),(s,1)).copy().view(t).reshape(-1,k)
        else:r=np.frombuffer(B,t,a['count']*k,o).reshape(-1,k).copy()
        if a.get('normalized'):r=np.maximum(r/float(np.iinfo(t).max),-1)
        return r
    def mat(n):
        if 'matrix' in n:return np.array(n['matrix']).reshape(4,4).T
        M=np.eye(4);q=n.get('rotation',[0,0,0,1]);x,y,z,w=q;R=np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]]);M[:3,:3]=R*np.array(n.get('scale',[1,1,1]));M[:3,3]=n.get('translation',[0,0,0]);return M
    P=[]
    def baja(i,M,nom):
        n=j['nodes'][i];M=M@mat(n);nom=nom+[n.get('name','')]
        if 'mesh' in n:
            for p in j['meshes'][n['mesh']]['primitives']:
                a=p['attributes'];V=acc(a['POSITION']).astype(float)@M[:3,:3].T+M[:3,3];N=acc(a['NORMAL']).astype(float)@np.linalg.inv(M[:3,:3]);N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9
                C=acc(a['COLOR_0']).astype(float) if 'COLOR_0' in a else np.ones((len(V),4));C=np.c_[C,np.ones(len(C))] if C.shape[1]==3 else C
                P.append(dict(nom=nom,mat=j['materials'][p['material']]['name'],P=V,N=N,U=acc(a['TEXCOORD_0']).astype(float) if 'TEXCOORD_0' in a else np.zeros((len(V),2)),C=C,I=acc(p['indices']).reshape(-1,3).astype(np.int64)))
        for c in n.get('children',[]):baja(c,M,nom)
    for i in j['scenes'][0]['nodes']:baja(i,np.eye(4),[])
    return P
def escribe(f,P):   # cada parte, un nodo suelto con su nombre
    bu=b'';V=[];A=[];N=[];Me=[];Ma=[];im={}
    def add(x,t,ty,**k):
        nonlocal bu;V.append(dict(buffer=0,byteOffset=len(bu),byteLength=x.nbytes));bu+=x.tobytes();bu+=b'\0'*(-len(bu)&3);A.append(dict(bufferView=len(V)-1,componentType=t,count=len(x) if x.ndim>1 else x.size,type=ty,**k));return len(A)-1
    G={}
    for p in P:G.setdefault(p['nombre'] if 'nombre' in p else p['nom'][-1],[]).append(p)
    for nom,l in G.items():
        pr=[]
        for p in l:
            if not len(p['I']):continue
            v=p['P'].astype(np.float32);m=im.setdefault(p['mat'],len(im))
            if m==len(Ma):Ma.append(dict(name=p['mat'],doubleSided=True,pbrMetallicRoughness={}))
            pr.append(dict(material=m,indices=add(p['I'].astype(np.uint32).ravel(),5125,'SCALAR'),attributes=dict(POSITION=add(v,5126,'VEC3',min=v.min(0).tolist(),max=v.max(0).tolist()),NORMAL=add(p['N'].astype(np.float32),5126,'VEC3'),TEXCOORD_0=add(p['U'].astype(np.float32),5126,'VEC2'),COLOR_0=add(np.clip(np.round(p['C']*255),0,255).astype(np.uint8),5121,'VEC4',normalized=True))))
        if pr:Me.append(dict(primitives=pr,name=nom));N.append(dict(mesh=len(Me)-1,name=nom))
    j=json.dumps(dict(asset=dict(version='2.0'),scene=0,scenes=[dict(nodes=list(range(len(N))))],nodes=N,meshes=Me,materials=Ma,accessors=A,bufferViews=V,buffers=[dict(byteLength=len(bu))])).encode();j+=b' '*(-len(j)&3)
    open(f,'wb').write(struct.pack('<4sII',b'glTF',2,28+len(j)+len(bu))+struct.pack('<II',len(j),0x4E4F534A)+j+struct.pack('<II',len(bu),0x004E4942)+bu)
def partes(p):   # componentes conexas, juntando por posición
    from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import connected_components as cc
    _,r=np.unique(np.round(p['P']/2e-4).astype(np.int64),axis=0,return_inverse=True);r=r.ravel();I=r[p['I']];n=r.max()+1;g=coo_matrix((np.ones(len(I)*2),(np.r_[I[:,0],I[:,1]],np.r_[I[:,1],I[:,2]])),(n,n));return cc(g,False)[1][r]
