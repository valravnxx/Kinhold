import sys;sys.path.insert(0,'.')
import ver;from interior import *
P=Barco();interior(P)
g={}
for p in P.p:g[p[0]]=g.get(p[0],0)+len(p[3])
print(len(P.p),g,P.malas[:9])
T=[(ZA,YCAM),(ZR,YS),(99,YR)]
Q=[]
for p in P.p:
    c=(p[2].max(0)+p[2].min(0))/2;t=next(y for z,y in T if c[2]<z)+1.75
    if p[2].min(0)[1]<t-.05 and not (p[2].max(0)[1]-p[2].min(0)[1]>2.6):Q.append(p)
P.p=Q;ver.monta(P)
ver.foto('/tmp/c1.png',(0,7,-3.6),(0,-1,-.6),24);ver.foto('/tmp/c2.png',(0,5.5,2.2),(0,-.6,7),26);ver.foto('/tmp/c3.png',(0,7,-7),(0,.9,-10.3),26);ver.foto('/tmp/c4.png',(0,5.4,-1.5),(0,-1,3.2),24)
