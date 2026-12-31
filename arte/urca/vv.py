import sys;sys.path.insert(0,'.')
import ver;from cubierta import *
P=Barco();casco(P);cubierta(P);print(len(P.p),sum(len(p[3]) for p in P.p),P.malas[:9])
for i,p in enumerate(P.p):
    if p[0]=='eslinga':P.p[i]=(p[0],p[1],p[2]+A([0,6.0,2.5]),*p[3:])
ver.monta(P)
ver.foto('/tmp/c1.png',(-7,9,-3),(.6,2.2,3),28);ver.foto('/tmp/c2.png',(0,8.5,17),(0,2.4,7),32);ver.foto('/tmp/c3.png',(-4,8,-3),(0,3.4,-10),30);ver.foto('/tmp/c4.png',(-1.6,5,-1.5),(2.2,2.5,2.2),26)
