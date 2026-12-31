import json,struct,sys,numpy as np
def abre(p):
    b=open(p,'rb').read();n=struct.unpack('<I',b[12:16])[0];return json.loads(b[20:20+n]),b[28+n:]
T={5126:'f4',5123:'u2',5121:'u1',5122:'i2',5120:'i1',5125:'u4'};N={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4,'MAT4':16}
def acc(j,b,i):
    a=j['accessors'][i];v=j['bufferViews'][a['bufferView']];t=np.dtype(T[a['componentType']]);k=N[a['type']];o=v.get('byteOffset',0)+a.get('byteOffset',0);s=v.get('byteStride',t.itemsize*k);n=a['count']
    r=np.ndarray((n,k),t,b,o,(s,t.itemsize)).astype('f8')
    if a.get('normalized'):r=np.maximum(r/{'u1':255,'i1':127,'u2':65535,'i2':32767}[T[a['componentType']]],-1)
    return r
