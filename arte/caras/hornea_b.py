import numpy as np
def bar(p,A,B,C):
    v0,v1,v2=B-A,C-A,p-A;d00,d01,d11,d20,d21=v0@v0,v0@v1,v1@v1,v2@v0,v2@v1;d=d00*d11-d01*d01
    if abs(d)<1e-18:return np.array([1.,0,0])
    v=(d11*d20-d01*d21)/d;w=(d00*d21-d01*d20)/d;return np.array([1-v-w,v,w])
