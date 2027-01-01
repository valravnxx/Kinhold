import numpy as np
from scipy.spatial.transform import Rotation as Ro
class Bvh:
    def __init__(s,p):
        L=open(p).read().split('\n');s.n=[];s.pa=[];s.o=[];s.ch=[];st=[];i=0;fin=False
        while 'MOTION' not in L[i]:
            w=L[i].split()
            if w and w[0] in('ROOT','JOINT','End'):
                s.n.append(w[1] if w[0]!='End' else s.n[st[-1]]+'_fin');s.pa.append(st[-1] if st else -1);s.ch.append([]);s.o.append(None);k=len(s.n)-1
            elif w and w[0]=='{':st.append(k)
            elif w and w[0]=='}':st.pop()
            elif w and w[0]=='OFFSET':s.o[st[-1]]=np.array(w[1:4],float)
            elif w and w[0]=='CHANNELS':s.ch[st[-1]]=w[2:]
            i+=1
        N=int(L[i+1].split()[1]);s.dt=float(L[i+2].split()[2]);s.D=np.array([l.split() for l in L[i+3:i+3+N]],float);s.o=np.array(s.o)
    def pose(s,f):
        """f: cuadro (0 = postura en T). Devuelve giros y sitios en el mundo"""
        d=s.D[f];c=0;R=[];P=[]
        for i in range(len(s.n)):
            t=s.o[i].copy();e='';a=[]
            for h in s.ch[i]:
                if h.endswith('position'):t['XYZ'.index(h[0])]=d[c]
                else:e+=h[0];a.append(d[c])
                c+=1
            r=Ro.from_euler(e,a,degrees=True) if e else Ro.identity();p=s.pa[i]
            if p<0:R.append(r);P.append(t)
            else:R.append(R[p]*r);P.append(P[p]+R[p].apply(t))
        return {n:R[i] for i,n in enumerate(s.n)},{n:P[i] for i,n in enumerate(s.n)}
