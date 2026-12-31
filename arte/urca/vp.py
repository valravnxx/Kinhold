import sys;sys.path.insert(0,'.')
import ver;from barco import *
P=todo();g={}
for p in P.p:g[p[0]]=g.get(p[0],0)+len(p[3])
print(g,sum(g.values()),len(P.p),P.malas[:9])
P.p=[p for p in P.p if p[0] not in('moton','garrucho','barrilito','eslinga','interior','mecha')]
ver.monta(P)
ver.foto('/tmp/c1.png',(-34,11,18),(0,8.5,2),30);ver.foto('/tmp/c2.png',(-14,17,3),(0,13,-.4),35);ver.foto('/tmp/c3.png',(-4,7.4,-15.5),(0,4,-9),26);ver.foto('/tmp/c4.png',(-9,4.5,22),(0,3.4,12.5),35)
