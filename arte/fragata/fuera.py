"""Busca piezas de dentro que asoman por fuera del casco."""
from barco import *
P=Barco();casco(P);n0=len(P.p);
if 1:cubierta(P);interior(P)
from collections import Counter
for i,p in enumerate(P.p):
    if p[0] in("eslinga","cubierta","alcazar","braga","molinete","rosa","lumbre","vidrios") or p[0].startswith('canon'):continue
    V=p[2];
    if i<n0:continue
    m=(V[:,1]<A([float(yr(z))-.1 for z in V[:,2]]))&(V[:,1]>-2.8)
    if not m.any():continue
    W=V[m];d=np.abs(W[:,0])-A([media(z,y) for z,y in W[:,1:][:,::-1]])
    if d.max()>-.02:j=d.argmax();print(i,p[0],p[1],np.round(d.max(),2),np.round(W[j],2),np.round(V.min(0),2),np.round(V.max(0),2))
