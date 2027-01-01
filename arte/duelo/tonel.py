"""El tonel de los pulsos, de pie: el barril de duelas de los barcos (cuter2/cubierta.py), más alto, con un tablero redondo encima, gastado, con su raya de
tiza en medio y la cuenta de los pulsos a cortes de navaja en el canto. Con los materiales del barco; sale a rec/tonel.glb. python3 tonel.py [gltfpack], desde esta carpeta.
Origen: en el suelo, en el eje. Los que juegan van a un lado y otro en z. Medidas, en src/logica/pulso_sitios.js (alto 1.13)."""
import sys,subprocess;sys.path.insert(0,'../cuter2')
from base import *
from cubierta import barril
from casco import clavo
H=1.13;G=.042;RT=.345
def tablero(P):
    n=P.r;cor=[-RT,-.205,-.065,.075,.215,RT];cols=['#9c744c','#ab8258','#a57b50','#b0875c','#94693f']
    for k,(a,b) in enumerate(zip(cor,cor[1:])):          # cinco tablas a lo largo de z, cortadas en redondo y con el canto matado
        x0,x1=a+.0012,b-.0012;w=np.linspace(x0,x1,11);f=lambda q,r:math.sqrt(max(r*r-min(abs(q),r-1e-4)**2,0.0009));y=H+n.uniform(-.0012,.0006);S=[]
        for dy,r in((-G,RT-.008),(-G+.008,RT),(-.009,RT),(-.003,RT-.004),(0,RT-.012)):
            e=.004 if dy==0 else .0015 if dy==-.003 else 0;ww=np.linspace(x0+e,x1-e,11);S.append([(q,y+dy,f(q,r)) for q in ww]+[(q,y+dy,-f(q,r)) for q in ww[::-1]])
        P(cose(S),'roble',cols[k],.06)
    for s in(-1,1):P(caja((0,H-G-.015,s*.15),(.50,.030,.065),None,.006,0,2),'roble','#6b4a30')     # los dos barrotes que las unen
    for s in(-1,1):
        for x in(-.27,-.135,.005,.145,.27):clavo(P,(x,H+.0005,s*.15),(0,1,0),r=.0075,h=.0022)
    P(aro(RT+.001,.0045,48,8).en((0,H-.025,0),None,(1,2.3,1)),'hierro','#57504a',.03)
def raya(P):
    n=P.r;x=-.27
    while x<.26:l=n.uniform(.03,.07);P(lamina([[(x+l*t,H+.0016,s*.0035+n.uniform(-.0007,.0007)) for t in(0,.33,.66,1)] for s in(-1,1)],.0012),'pintada','#d9d2c0',.05);x+=l+n.uniform(.003,.012)
def cuenta(P):
    """cortes de navaja junto al canto, de cinco en cinco, uno por pulso ganado; y dos sitios oscuros de tanto apoyar el codo"""
    n=P.r
    for s in(-1,1):
        x=-.085*s+.16*s
        for g in range(2):
            for k in range(4):P(barre([(x+k*.011*s,H+.0006,s*.262+n.uniform(-.002,.002)),(x+k*.011*s+n.uniform(-.002,.002),H+.0006,s*.232+n.uniform(-.002,.002))],redondo(.0026,.0022,.0006),(1,0,0)),'roble','#3a2616')
            P(barre([(x-.005*s,H+.0008,s*.238),(x+.038*s,H+.0008,s*.256)],redondo(.0026,.0022,.0006),(1,0,0)),'roble','#3a2616');x-=.062*s
if __name__=='__main__':
    P=Barco(1710)
    with P.grupo('tonel'):barril(P,0,0,0,.30,H-G-.028,None,False,'roble',.1);tablero(P);raya(P);cuenta(P)
    V=np.concatenate([p[2] for p in P.p]);print('triángulos',sum(len(p[3]) for p in P.p),'piezas',len(P.p),'abiertas',P.malas,'medidas',V.min(0).round(3),V.max(0).round(3));saca_barco(P,'/tmp/tonel.glb',{},.8,(),28)
    subprocess.run([sys.argv[1] if len(sys.argv)>1 else 'gltfpack','-i','/tmp/tonel.glb','-o','../../rec/tonel.glb','-kn','-km','-kv','-vpf','-vtf','-vn','8','-cc'],check=True)
