# El agarre del pulso: cada dedo se cierra hasta tocar la otra mano. Antes, python3 pruebas/saca_mano.py (saca la mano del juego a /tmp/mano.json). python3 pulso.py, desde esta carpeta -> /tmp/agarre.npy y lo que va en AGA y D.pulso de oficio.js
import sys,math;sys.path.insert(0,'/home/claude/o')
from pulso_mano import *
from scipy.optimize import minimize
P0,M0=pose(dedos([0]*12,[(0,0,0)]*3))
j=lambda M,o:M[o+'_r'][:3,3]
# puntas: hasta dónde llega la malla de cada última falange
TIP={}
for n in NOM+['pulgar']:
    o=n+'3_r';k=B.index(o);s=W[:,k]>.6;L=(np.linalg.inv(M0[o])@np.c_[P0[s],np.ones(s.sum())].T).T[:,:3];y=L[:,1].max();TIP[n]=np.array([np.median(L[L[:,1]>y-.5][:,0]),y,np.median(L[L[:,1]>y-.5][:,2])])
def segs(M):
    S=[];N=[]
    for n,wx in zip(NOM,(1.9,.5,-.9,-2.3)):
        a=np.array([wx,1.2,.0]);S.append((a,j(M,n+'1')));N.append('palma_'+n)
        p=[j(M,n+'1'),j(M,n+'2'),j(M,n+'3'),(M[n+'3_r']@np.r_[TIP[n],1])[:3]]
        for k in range(3):S.append((p[k],p[k+1]));N.append(n+str(k+1))
    p=[j(M,'pulgar1'),j(M,'pulgar2'),j(M,'pulgar3'),(M['pulgar3_r']@np.r_[TIP['pulgar'],1])[:3]]
    for k in range(3):S.append((p[k],p[k+1]));N.append('pulgar'+str(k+1))
    return np.array(S),N
S0,N=segs(M0)
def dps(p,S):
    a=S[:,0];d=S[:,1]-a;t=np.clip(((p[:,None]-a)*d).sum(-1)/(d*d).sum(-1),0,1);return np.linalg.norm(p[:,None]-a-t[...,None]*d,axis=-1)
dd=dps(P0,S0);ne=dd.argmin(1);RAD=np.array([np.median(dd[ne==k,k]) if (ne==k).sum()>4 else 1. for k in range(len(N))])
if __name__=='__main__':print(dict(zip(N,RAD.round(2))));print({k:v.round(1).tolist() for k,v in TIP.items()})
RAD[[N.index(x) for x in N if x[3:]=='']]
TT=np.linspace(0,1,6);IP=[i for i,x in enumerate(N) if 'palma' in x]
# extremos de las falanges sin la tapa de la punta, para que la cápsula no sobresalga
def otra(X,c,el):
    u=np.array([math.cos(el),math.sin(el),0.]);d=X-c;return c+2*(d@u)[...,None]*u-d   # media vuelta alrededor de la vertical
import math
def abre(x):return x[:3],x[3],x[4:16],x[16:25].reshape(3,3),x[25:29]
def puntos(S,r):
    L=np.linalg.norm(S[:,1]-S[:,0],axis=1);return (S[:,0,None]*(1-TT[None,:,None])+S[:,1,None]*TT[None,:,None])
def coste(x,det=False):
    c,el,an,pu,ab=abre(x);_,M=poseM(an,pu,ab);S,_n=segs(M);S=S.copy()
    for i,nn in enumerate(N):
        if nn.endswith('3'):d=S[i,1]-S[i,0];l=np.linalg.norm(d);S[i,1]-=d/l*min(RAD[i]*.9,l*.6)
    O=otra(S,c,el);Pn=puntos(S,RAD);D=dps(Pn.reshape(-1,3),O).reshape(len(N),len(TT),len(N))-RAD[:,None,None]-RAD[None,None,:];Dm=D.min((1,2));pen=np.minimum(D+.12,0)
    f=60*(pen**2).sum()
    for i,nn in enumerate(N):
        if nn[-1] in '23':f+=(1.6 if nn[-1]=='3' else .9)*max(0,Dm[i]-.0)**2*(1.5 if 'pulgar' in nn else 1)
    f+=3*sum(max(0,Dm[i])**2 for i in IP[:3])
    # los dedos propios, sin montarse
    own=dps(Pn.reshape(-1,3),S).reshape(len(N),len(TT),len(N))-RAD[:,None,None]-RAD[None,None,:]
    for a,b in((1,5),(2,6),(3,7),(5,9),(6,10),(7,11),(9,13),(10,14),(11,15)):f+=8*(np.minimum(own[a,:,b]+.25,0)**2).sum()
    for a in(16,17,18):
        for b in(1,2,3,5,6,7):f+=8*(np.minimum(own[a,:,b]+.2,0)**2).sum() if a>16 else 0
    pr=np.array([55,62,38]*4);f+=.25*(((an-pr)/22)**2).sum()+40*(np.minimum(an-2,0)**2).sum()/100+40*(np.maximum(an-np.array([88,105,70]*4),0)**2).sum()/100
    f+=.5*sum(((an[k+3]-an[k])/16)**2 for k in range(9))
    f+=.35*((pu/np.array([[22,22,22],[28,10,10],[34,8,8]]))**2).sum()+.6*((ab/5)**2).sum()+.5*((c[:2]-np.array([2.2,8.6]))**2).sum()/1.5+2*((el-(math.pi/2-CEL))/.06)**2
    if det:return f,Dm,D.min(),S
    return f
CEL=math.atan2(.64,.77);CEL=float(sys.argv[1]) if len(sys.argv)>1 else 0.69
def poseM(an,pu,ab):
    q=dedos(an,pu,ab);MA={'RightHand':np.eye(4)}
    for o in ORD:
        m=np.eye(4);m[:3,:3]=Ro.from_quat(q[o]).as_matrix();m[:3,3]=POS[o];MA[o]=MA[D_['h'][o]['pa']]@m
    return None,MA
D_=D
if __name__=='__main__':
    mejor=None
    for cz in(1.8,2.3):
        for p1 in((0,0,0),(0,25,0),(0,-25,0),(-20,0,0),(20,0,0)):
            x=np.r_[2.2,8.6,cz,math.pi/2-CEL,[30,40,25]*4,p1,(0,0,0),(0,0,0),[0]*4]
            CELg=math.pi/2-CEL;globals()['CEL_']=CELg
            r=minimize(coste,x,method='L-BFGS-B',options=dict(maxiter=160,maxfun=9000));print(cz,p1,round(r.fun,2),flush=True)
            if mejor is None or r.fun<mejor.fun:mejor=r
    np.save('/tmp/agarre.npy',mejor.x);f,Dm,mn,S=coste(mejor.x,True);c,el,an,pu,ab=abre(mejor.x);print(f,c.round(2),round(el,3),an.round(0).reshape(4,3).tolist(),pu.round(0).tolist(),ab.round(1));print({n:round(v,2) for n,v in zip(N,Dm)},mn)
