from lee import *
from scipy.spatial.transform import Rotation as Ro
class Esq:
    def __init__(s,p):
        s.j,s.b=abre(p);N=s.j['nodes'];s.N=N;s.nom=[n.get('name',str(i)) for i,n in enumerate(N)];s.ix={n:i for i,n in enumerate(s.nom)}
        s.pa=[-1]*len(N)
        for i,n in enumerate(N):
            for c in n.get('children',[]):s.pa[c]=i
        s.ord=[];v=lambda i:(s.ord.append(i),[v(c) for c in N[i].get('children',[])]);[v(i) for i in range(len(N)) if s.pa[i]<0]
        s.t=np.array([n.get('translation',[0,0,0]) for n in N],float);s.q=np.array([n.get('rotation',[0,0,0,1]) for n in N],float);s.s=np.array([n.get('scale',[1,1,1]) for n in N],float)
        k=s.j['skins'][0];s.jo=k['joints'];I=acc(s.j,s.b,k['inverseBindMatrices']).reshape(-1,4,4).transpose(0,2,1);s.bind={s.nom[a]:np.linalg.inv(m) for a,m in zip(s.jo,I)}
    def anim(s,i=0,n=None):
        A=s.j['animations'];a=A[i] if n is None else next(x for x in A if x['name']==n);C={}
        for c in a['channels']:
            q=a['samplers'][c['sampler']];C[(s.nom[c['target']['node']],c['target']['path'])]=(acc(s.j,s.b,q['input'])[:,0],acc(s.j,s.b,q['output']),q.get('interpolation','LINEAR'))
        return C,max(v[0][-1] for v in C.values())
    def pose(s,C,t):
        T,Q,S=s.t.copy(),s.q.copy(),s.s.copy()
        for (n,p),(k,v,it) in C.items():
            i=s.ix[n];a=np.clip(np.searchsorted(k,t,'right')-1,0,len(k)-1);b=min(a+1,len(k)-1);f=0 if a==b or it=='STEP' else np.clip((t-k[a])/(k[b]-k[a]),0,1);x,y=v[a],v[b]
            if p=='rotation':
                if x@y<0:y=-y
                z=x*(1-f)+y*f;Q[i]=z/np.linalg.norm(z)
            else:(T if p=='translation' else S)[i]=x*(1-f)+y*f
        R={};P={};E={}
        for i in s.ord:
            r=Ro.from_quat(Q[i]);p=s.pa[i]
            if p<0:R[i],P[i],E[i]=r,T[i],S[i]
            else:R[i]=R[p]*r;P[i]=P[p]+R[p].apply(E[p]*T[i]);E[i]=E[p]*S[i]
        return {s.nom[i]:R[i] for i in R},{s.nom[i]:P[i] for i in P}
