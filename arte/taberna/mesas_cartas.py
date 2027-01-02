"""Las mesas de cartas de las tabernas: la redonda del póker y la de media luna del blackjack, con su paño; el taburete, la caja de la banca, la palmatoria y las monedas.
Con los materiales del barco; sale a rec/mesas_cartas.glb. python3 mesas_cartas.py [gltfpack], desde esta carpeta. Cada pieza, con su origen en el suelo (las mesas y el taburete) o en la tabla (lo demás).
Medidas y plazas, en src/logica/cartas_sitios.js: la tabla a .76; quien reparte, en -z."""
import sys,subprocess;sys.path.insert(0,'../cuter2')
from base import *
from casco import clavo
H=.76;PANO='#2f5a3c';PANO2='#6a2a2c'
# ---- contornos: una lista cerrada de (x, z); metido(k) lo encoge k metros hacia dentro
def circulo(r,n=64):return [(r*math.cos(t),r*math.sin(t)) for t in np.arange(n)*2*PI/n]
def medialuna(r=.80,cz=-.22,fondo=-.45,esq=.135,n=96):
    """arco grande por delante y recto por detrás, con las esquinas redondas: un círculo cortado, y repartido en puntos iguales"""
    from shapely.geometry import Point,box
    q=Point(0,cz).buffer(r,128).intersection(box(-2,fondo,2,2)).buffer(-esq,64).buffer(esq,64).exterior;L=q.length;P=[q.interpolate(L*i/n) for i in range(n)];P=[(p.x,p.y) for p in P]
    return P if sum(P[i][0]*P[(i+1)%n][1]-P[(i+1)%n][0]*P[i][1] for i in range(n))>0 else P[::-1]
def metido(C,k):
    P=A(C,float);T=np.roll(P,-1,0)-np.roll(P,1,0);N=np.stack([-T[:,1],T[:,0]],1);N/=np.linalg.norm(N,axis=1)[:,None]
    if (N*(P-P.mean(0))).sum()>0:N=-N
    return P+N*k
def placa(C,capas):return cose([[(x,y,z) for x,z in metido(C,k)] for k,y in capas])
def cerco(C,pf):
    """una moldura que da la vuelta: pf, el perfil cerrado [(metido, alto)…]"""
    an=[metido(C,k) for k,_ in pf];return cose([[(an[j][i][0],pf[j][1],an[j][i][1]) for j in range(len(pf))] for i in range(len(C))],True)
def tachuelas(P,C,k,y,cada):
    Q=metido(C,k);d=0
    for i in range(len(Q)):
        a,b=Q[i],Q[(i+1)%len(Q)];l=np.linalg.norm(b-a)
        while d<l:p=a+(b-a)*d/l;P(torno([(.0001,0),(.0052,0),(.0046,.0016),(.0022,.0030),(.0001,.0034)],6).en((p[0],y,p[1])),'bronce','bronce',.10);d+=cada
        d-=l
def raya(P,pts,w=.0055,cierra=False,col='#d9c48a'):
    """una raya bordada en el paño: una cinta finísima"""
    Q=A(pts,float);n=len(Q);T=(np.roll(Q,-1,0)-np.roll(Q,1,0)) if cierra else np.gradient(Q,axis=0);N=np.stack([-T[:,1],T[:,0]],1);N/=np.linalg.norm(N,axis=1)[:,None]
    S=[[(q[0]+m[0]*u,H+.0118+v,q[1]+m[1]*u) for u,v in((-w/2,0),(w/2,0),(w/2,.0009),(-w/2,.0009))] for q,m in zip(Q,N)];P(cose(S,cierra),'lana',col,.05)
def tablero(P,C,pano,k0=.075):
    P(placa(C,[(.022,H-.044),(.008,H-.040),(.002,H-.030),(.002,H-.014),(.008,H-.008),(.03,H-.006)]),'roble','#5b3820',.05)                     # la tabla
    P(placa(C,[(k0+.004,H-.010),(k0-.002,H-.004),(k0,H+.0088),(k0+.006,H+.0112),(k0+.03,H+.0118)]),'lana',pano,.03)                          # el paño, un poco más bajo que el reborde
    P(cerco(C,[(.004,H-.012),(.000,H+.002),(.003,H+.016),(.014,H+.026),(.034,H+.029),(.054,H+.026),(.066,H+.017),(.070,H+.004),(.066,H-.008)]),'liso','#4a2417',.04)   # el reborde, acolchado en cuero
    P(cerco(C,[(-.006,H-.032),(-.010,H-.026),(-.010,H-.018),(-.005,H-.012),(.006,H-.012),(.006,H-.032)]),'roble','#7a4c2a',.05)
    tachuelas(P,C,-.0015,H-.003,.032)
def pie_torneado(P,x,z,r=.030,h=H-.044):
    pf=suave([(.0001,0),(r*.75,0),(r*.95,.012),(r*.8,.035),(r*.52,.055),(r*.62,.10),(r*.95,.17),(r*1.10,.24),(r*.72,.30),(r*.60,.315),(r*1.15,.335),(r*1.15,.355),(r*.62,.375),(r*.70,.43),(r*1.0,.50),(r*.66,.545),(r*1.12,.560),(r*1.12,h-.11)],2)
    P(torno(pf,16).en((x,0,z)),'roble','#6b4226',.06);P(caja((x,h-.055,z),(r*2.35,.11,r*2.35),None,.005),'roble','#6b4226',.06)
def poker(P):
    C=circulo(.745);tablero(P,C,PANO);raya(P,circulo(.50,72),.005,True);raya(P,circulo(.515,72),.0022,True)
    P(cerco(circulo(.56,48),[(0,H-.115),(0,H-.044),(.022,H-.044),(.022,H-.115)]),'roble','#5f3b22',.05);P(cerco(circulo(.565,48),[(-.004,H-.124),(-.004,H-.112),(.024,H-.112),(.024,H-.124)]),'roble','#7a4c2a',.05)
    for g in range(4):P(caja((0,H-.060,0),(1.08,.030,.055),rot(0,g*PI/4,0),.005),'roble','#4f3019',.05)
    P(torno(suave([(.0001,.115),(.075,.115),(.088,.135),(.080,.175),(.052,.205),(.060,.245),(.092,.315),(.100,.375),(.078,.44),(.048,.485),(.046,.505),(.072,.52),(.072,.54),(.050,.555),(.058,.60),(.115,.655),(.150,.675),(.150,.690),(.0001,.690)],2),28),'roble','#6b4226',.05)
    for k in range(4):                                       # cuatro patas de voluta, entre plaza y plaza
        a=k*PI/2+PI/4;c,s=math.cos(a),math.sin(a);Q=curva([(r*c,y,r*s) for r,y in((.055,.17),(.14,.205),(.23,.16),(.31,.060),(.375,.030),(.42,.040))],22);P(barre(Q,redondo(.050,.060,.016,2),(0,1,0),[1.15-.030*i for i in range(len(Q))]),'roble','#6b4226',.05);P(torno(suave([(.0001,0),(.024,0),(.032,.012),(.030,.026),(.018,.036),(.0001,.038)],2),14).en((.395*c,0,.395*s)),'roble','#5b3820',.05)
def blackjack(P):
    C=medialuna();tablero(P,C,PANO2);Ce=(0,-.22)
    for g in(-60,-20,20,60):                                 # un redondel para cada apuesta, y el hueco de las cartas
        a=g*PI/180;c,s=math.cos(a),math.sin(a);x,z=Ce[0]+.555*s,Ce[1]+.555*c;raya(P,[(x+u,z+w) for u,w in circulo(.048,28)],.0045,True);raya(P,[(x+u,z+w) for u,w in circulo(.040,28)],.0018,True)
        q=[(-.072,-.055),(.072,-.055),(.072,.055),(-.072,.055)];L=[]
        for i in range(4):
            p0,p1=A(q[i]),A(q[(i+1)%4]);L+=[tuple(p0+(p1-p0)*t) for t in np.linspace(0,1,7)[:-1]]
        x,z=Ce[0]+.405*s,Ce[1]+.405*c;raya(P,[(x+u*c+w*s,z-u*s+w*c) for u,w in L],.0022,True)
    raya(P,[(Ce[0]+.270*math.sin(t),Ce[1]+.270*math.cos(t)) for t in np.linspace(-1.25,1.25,40)],.0045)
    for x in(-.60,.60):pie_torneado(P,x,-.345)
    for x in(-.46,.46):pie_torneado(P,x,.26)
    P(caja((0,H-.082,-.355),(1.14,.075,.022),None,.004),'roble','#5f3b22',.05);P(caja((0,H-.082,.27),(.86,.075,.022),None,.004),'roble','#5f3b22',.05)
    for s in(-1,1):P(barre([(s*.60,H-.082,-.345),(s*.46,H-.082,.26)],redondo(.022,.075,.004),(0,1,0)),'roble','#5f3b22',.05);P(barre([(s*.60,.085,-.345),(s*.46,.085,.26)],redondo(.024,.030,.006),(0,1,0)),'roble','#5b3820',.05)
    P(caja((0,.085,-.04),(1.03,.028,.024),None,.006),'roble','#5b3820',.05)
def taburete(P):
    P(torno(suave([(.0001,.395),(.140,.395),(.158,.402),(.164,.415),(.158,.428),(.0001,.430)],2),28),'roble','#6b4226',.05);P(torno(suave([(.0001,.426),(.150,.426),(.160,.434),(.152,.448),(.110,.458),(.0001,.461)],2),28),'liso','#5a2a1c',.04)
    for k in range(22):a=k*2*PI/22;P(torno([(.0001,0),(.0044,0),(.0038,.0014),(.0001,.0030)],6).en((.1615*math.cos(a),.424,.1615*math.sin(a)),rot(0,-a,0)@rot(0,0,-PI/2)),'bronce','bronce',.1)
    pies=[]
    for k in range(3):
        a=k*2*PI/3+.4;c,s=math.cos(a),math.sin(a);p0=A([.105*c,.400,.105*s]);p1=A([.175*c,0,.175*s]);pies.append(p0+(p1-p0)*.66);t=np.linspace(0,1,15);P(tubo([p0+(p1-p0)*u for u in t],[.017,.0165,.0140,.0180,.0190,.0150,.0155,.0175,.0190,.0180,.0200,.0150,.0140,.0155,.0130],10),'roble','#6b4226',.06)
    for k in range(3):P(tubo([pies[k],(pies[k]+pies[(k+1)%3])/2,pies[(k+1)%3]],[.0085,.0115,.0085],8),'roble','#5b3820',.05)
def caja_banca(P):
    """la bandeja de la banca: seis canales con sus monedas de canto"""
    P(caja((0,.006,0),(.300,.012,.120),None,.003),'roble','#5b3820',.05)
    for s in(-1,1):P(caja((0,.016,s*.056),(.300,.022,.010),None,.003),'roble','#7a4c2a',.05);P(caja((s*.146,.016,0),(.010,.022,.104),None,.003),'roble','#7a4c2a',.05)
    for k in range(1,6):P(caja((-.141+k*.047,.015,0),(.006,.014,.104),None,.002),'roble','#6b4226',.05)
    n=P.r
    for k in range(6):
        oro=k in(0,5);m=int(n.integers(14,22))
        for i in range(m):P(torno([(.0001,0),(.0166,0),(.0172,.0005),(.0172,.0021),(.0166,.0026),(.0001,.0026)],14).en((-.1175+k*.047,.0285,-.047+i*.0043),rot(PI/2+n.uniform(-.06,.06),0,0)),'liso','#d39a2c' if oro else '#c1beb4',.08)
def zapato(P):
    """el cajón del que salen las cartas, con la boca inclinada"""
    f=lambda x:[(x,0,.085),(x,0,-.075),(x,.070,-.075),(x,.074,-.020),(x,.026,.085)]
    for s in(-1,1):P(cose([f(s*.0455),f(s*.0390)]),'roble','#5b3820',.05)
    P(caja((0,.0035,0),(.080,.007,.155),None,.002),'roble','#5b3820',.05);P(caja((0,.036,-.071),(.080,.068,.007),None,.002),'roble','#7a4c2a',.05)
    for i in range(3):P(caja((0,.040-i*.0016,-.012+i*.002),(.0630,.0010,.0900),rot(.42,0,0),.0003),'lona','#e8dcc0',.04)
    P(caja((0,.026,-.018),(.0630,.030,.088),rot(.42,0,0),.0006),'lona','#ded0b0',.03)
def palmatoria(P):
    P(torno(suave([(.0001,0),(.050,0),(.064,.006),(.068,.013),(.064,.014),(.048,.007),(.022,.007),(.016,.014),(.0165,.030),(.0195,.032),(.0195,.036),(.0125,.036),(.0125,.014),(.0001,.014)],2),26),'bronce','bronce',.06);a=A([aro_ for aro_ in curva([(.060,.012,0),(.085,.016,.004),(.094,.030,.0),(.080,.040,-.003),(.062,.030,0),(.058,.014,0)],18)]);P(tubo(a,.0034,7),'bronce','bronce',.06)
    P(torno(suave([(.0001,.012),(.0115,.012),(.0112,.10),(.0108,.128),(.0090,.131),(.0035,.126),(.0001,.126)],2),16),'lona','#eadfc2',.02);P(tubo([(0,.125,0),(.0006,.132,0),(.0016,.138,0)],[.0010,.0010,.0008],5),'liso','negro',.02);P(torno(suave([(.0001,.134),(.0034,.139),(.0046,.146),(.0034,.157),(.0014,.168),(.0001,.176)],2),10),'luz','#ffd89a',.0)
def moneda(P,r,h,mat,col):
    for g in(0,PI/2):P(caja((0,h*.93,0),(r*1.25,h*.16,r*.20),rot(0,g,0),.0002),mat,col,.02)   # la cruz
    P(torno([(.0001,0),(r*.96,0),(r,h*.22),(r,h*.78),(r*.96,h),(r*.86,h),(r*.83,h*.86),(.0001,h*.86)],16),mat,col,.02)
if __name__=='__main__':
    P=Barco(1710);L=[('poker',poker),('blackjack',blackjack),('taburete',taburete),('caja',caja_banca),('zapato',zapato),('palmatoria',palmatoria),('m1',lambda P:moneda(P,.0118,.0024,'liso','#b7b3a8')),('m10',lambda P:moneda(P,.0185,.0030,'liso','#cbc8be')),('m50',lambda P:moneda(P,.0165,.0030,'liso','#d39a2c'))]
    for i,(n,f) in enumerate(L):
        with P.grupo(n),P.en((i*3.,0,0)):f(P)
    print('piezas',len(P.p),'abiertas',P.malas);saca_barco(P,'/tmp/mesas.glb',{n:(i*3.,0,0) for i,(n,_) in enumerate(L)},.5,(),28)
    subprocess.run([sys.argv[1] if len(sys.argv)>1 else 'gltfpack','-i','/tmp/mesas.glb','-o','../../rec/mesas_cartas.glb','-kn','-km','-kv','-vpf','-vtf','-vn','8','-cc'],check=True)
