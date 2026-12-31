"""El tablón de anuncios de los dos puertos: el «tablón de encargos» del pueblo (oficina.py, tablon_pie), con los materiales del cúter y un tejadillo para la intemperie. Sale a rec/tablon.glb.
python3 tablon.py, desde esta carpeta. z hacia quien lo lee; origen en el suelo, en el centro."""
import sys,subprocess;sys.path.insert(0,'../cuter2')
from base import *
from casco import clavo
W,H,Y0=1.95,1.15,1.46
def papel(P,w,h,x,y,z,ang,n,sello,alz=.03):
    with P.en((x,Y0+y,z),R=rot(0,0,ang)):
        G=[[(u*w/2,v*h/2,.002+alz*max(0,u)**2*max(0,-v)**2) for u in np.linspace(-1,1,5)] for v in np.linspace(-1,1,5)];P(lamina(G,.0012),'lona','#efe3c4',.05)
        for k in range(n):
            l=w*(.78 if k<n-1 else .4)*P.r.uniform(.9,1);P(caja((-(w*.78-l)/2,h*(.33-.66*k/max(1,n-1)),.0030),(l,.0050,.0012),None,.0003),'liso','#3a2c20',.08)
        if sello:P(torno([(.018,-.002),(.020,.003),(.012,.005),(.011,.003)],12).en((w*.27,-h*.38,.003),rot(PI/2,0,0)),'liso','#8e1f1a',.05)
def tablon(P,papeles=True):
    m=round(H/.19)
    for k in range(m):P(caja((0,Y0-H/2+H*(k+.5)/m,.014),(W-.04,H/m-.003,.024),None,.004),'roble','#6b4a30',.12)
    for s in(-1,1):P(caja((s*(W/2-.03),Y0,.028),(.07,H+.06,.055),None,.010,n=2),'roble','#8a5d3a');P(caja((0,Y0+s*H/2,.028),(W-.08,.07,.055),None,.010,n=2),'roble','#8a5d3a')
    # pies, travesaño, tornapuntas y tejadillo a dos aguas
    for s in(-1,1):
        x=s*(W/2-.10);P(caja((x,1.12,-.05),(.09,2.24,.09),None,.012,1),'roble','#7a5133');P(caja((x,.045,0),(.11,.09,.56),None,.018,2),'roble','#6f4a2f')
        for q in(-1,1):P(barre([(x,.07,-.05+q*.23),(x,.40,-.05+q*.03)],redondo(.055,.05,.008),(1,0,0)),'roble','#7a5133')
        P(caja((x,2.245,-.0),(.07,.07,.44),None,.010,1),'roble','#7a5133')
    P(caja((0,.42,-.05),(W-.26,.08,.05),None,.010),'roble','#7a5133');P(caja((0,2.40,0),(W+.22,.05,.05),None,.010),'roble','#7a5133')
    for q in(-1,1):
        for k in range(3):
            d=.055+k*.085;P(caja((0,2.425-d*.62-k*.004+(2-k)*.004,q*d),(W+.30-P.r.uniform(0,.03),.018,.115),rot(q*.555,0,0),.005),'roble','#5f4734',.14)
    P(caja((0,2.445,0),(W+.32,.022,.09),None,.006),'roble','#5f4734')
    if not papeles:return
    # dos filas de papeles, cada uno distinto y torcido
    for k in range(9):
        c=5;x=-W/2+.25+(k%c)*(W-.50)/(c-1)+(.18 if k>=c else 0)+P.r.uniform(-.03,.03);y=H*.21*(1 if k<c else -1)+P.r.uniform(-.04,.04);w=P.r.uniform(.21,.27);h=P.r.uniform(.29,.38);z=.028+.003*(k%3);papel(P,w,h,x,y,z,P.r.uniform(-.09,.09),int(P.r.integers(6,11)),k%3==0);clavo(P,(x,Y0+y+h*.42,z+.004),(0,0,1),r=.010)
if __name__=='__main__':
    P=Barco(1711)
    with P.grupo('tablon'):tablon(P)
    print('triángulos',sum(len(p[3]) for p in P.p),'piezas abiertas',len(P.malas));saca_barco(P,'/tmp/tablon.glb',{},1.4,(),28)
    subprocess.run(['gltfpack','-i','/tmp/tablon.glb','-o','../../rec/tablon.glb','-kn','-km','-kv','-vpf','-vtf','-vn','8','-cc'],check=True)
