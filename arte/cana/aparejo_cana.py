"""La caña de dos tramos empatados, el anzuelo, el corcho, la piedra, la masa en su lebrillo, el balde de los peces vivos, la cesta y el cangrejo. Taller y materiales de la balandra.
python3 aparejo_cana.py -> aparejo_cana_b.glb. Tiene que decir «abiertas 0»."""
import sys;sys.path[:0]=['../balandra','../cuter2','../pesca']
from sal import *
def cana(P):
    """a lo largo de +y, del pie (0) a la punta (5). El pie, de caña gorda; la puntera, una vara fina empatada con hilo"""
    def radio(y):return float(np.interp(y,[0,.3,2.9,3.0,4.4,5.0],[.0175,.0178,.0125,.0120,.0052,.0026]))
    Y=[0.];paso=.17
    while Y[-1]<2.95:Y.append(Y[-1]+paso);paso=min(.30,paso*1.06)
    Y[-1]=3.02;r=np.random.default_rng(4);zig=lambda y:(.0035*math.sin(y*2.3+1),.0035*math.sin(y*3.1))
    for k,(a,b) in enumerate(zip(Y,Y[1:])):
        R=[];p=[]
        for t in(0,.02,.05,.5,.93,.965,.985,1):
            y=a+(b-a)*t;q=radio(y)*(1.07 if t<.03 else .985 if t<.06 else 1. if t<.95 else 1.10 if t<.99 else 1.05);x,z=zig(y);p.append([x,y,z]);R.append(q)
        P(tubo(p,R,14,(0,0,1)),'liso',('#a98a4b','#b3934f','#9d8246','#ab8a45')[k%4],.07,e=.45)
        x,z=zig(b);P(aro(radio(b)*1.00,.0013,18,6).en((x,b-.006,z)),'liso','#6d5730',.05)
    Q=[2.72+2.28*t for t in np.linspace(0,1,30)];P(tubo([[zig(y)[0]*max(0,(3.3-y)/.6)+.013*max(0,min(1,(3.1-y)/.1)),y,0] for y in Q],[radio(max(y,3.0))*(1+.05*math.sin(y*31)) for y in Q],10,(0,0,1)),'liso','#7d5c33',.05,e=.5)
    for c,n in((2.80,9),(2.965,9),(4.1,5),(4.93,9)):
        for k in range(n):P(aro(radio(c)+(.008 if c<3 else .0008),.0016,20,6).en((.006 if c<3 else 0,c+k*.0030,0)),'cabo','#8b7a58',.06,soga=.0016)
    for k in range(64):x,z=zig(.50);P(aro(radio(.5)+.0014,.0021,18,6).en((x,.42+k*.0042,z),rot(.05,0,.03)),'cabo','#7c6a49',.07,soga=.0021)
def anzuelo(P):
    """hierro forjado, con paletilla. Cuelga del hilo en el origen"""
    r=.0125;p=[[0,0,0],[0,-.012,0],[0,-.030,0]]+[[r-r*math.cos(a),-.034-r*math.sin(a)*1.05,0] for a in np.linspace(.15,3.0,12)]+[[2*r+.0012,-.0265,0]];P(tubo(p,[.00125]*3+[.0014]*10+[.0011,.0008,.0002],8,(0,0,1)),'hierro','hierro2');P(caja((0,.0005,0),(.0044,.005,.0012),None,.0005),'hierro','hierro2')
    P(barre([[2*r+.0008,-.0300,0],[2*r-.0025,-.0345,0],[2*r-.0045,-.0375,0]],redondo(.0014,.0012,.0003),(0,0,1),[1,.7,.2]),'hierro','hierro2')
def corcho(P):
    """corcho de tapón, labrado a navaja, con la pluma que lo atraviesa. Flota en el origen"""
    P(torno(suave([(.0005,-.030),(.010,-.027),(.0165,-.012),(.018,.004),(.0135,.019),(.006,.0255),(.0005,.0265)],3),22),'liso','#a5753f',.05,e=.25);P(torno([(.0005,-.048),(.0022,-.046),(.0026,.0),(.0026,.05),(.0016,.064),(.0005,.066)],10),'liso','#d9cfb4')
    for y in(-.018,.013):P(aro(.0165 if y<0 else .0160,.0011,20,6).en((0,y,0)),'cabo','#3a2c20',.05,soga=.0011)
    P(torno(suave([(.0005,.0272),(.0066,.0264),(.0142,.0195),(.0188,.0045),(.0184,.0005),(.0005,.0001)],2),22),'pintada','rojo',.05)
def piedra(P):
    """la potala chica: un canto con su hilo cruzado"""
    P(torno(suave([(.0005,-.020),(.010,-.0175),(.0155,-.004),(.0135,.010),(.006,.0165),(.0005,.0175)],3),16),'ladrillo' if 0 else 'liso','#6c6a62',.05,e=.3)
    for a in(0,PI/2):P(aro(.0168,.0011,22,6).en((0,-.001,0),rot(PI/2,a,0)),'cabo','cabo2',.05,soga=.0011)
def lebrillo(P):
    P(torno(suave([(.0005,0),(.070,0),(.078,.006),(.110,.052),(.118,.060),(.121,.066),(.113,.068),(.104,.056),(.070,.014),(.0005,.012)],2),36),'liso','#a4623f',.05,e=.5)
    P(aro(.1165,.0045,40,8).en((0,.066,0)),'liso','#c9a876',.03)
    r=np.random.default_rng(3);P(torno(suave([(.0005,.010),(.078,.016),(.090,.036),(.070,.060),(.036,.074),(.0005,.078)],3),30),'liso','#d9c396',.03,e=.35)
    for k in range(5):a=k*1.3;P(torno(suave([(.0005,-.013),(.011,-.009),(.015,.002),(.010,.012),(.0005,.015)],3),14).en((.045*math.cos(a),.070+.004*(k%2),.045*math.sin(a))),'liso','#dfcba0',.04,e=.3)
def balde(P):
    n=16
    for k in range(n):
        a=k*2*PI/n;q=[]
        for y,r0 in((0,.135),(.15,.150),(.29,.163)):q.append([math.sin(a)*r0,y,math.cos(a)*r0])
        P(barre(q,redondo(.0565,.016,.0035,2),(math.sin(a),0,math.cos(a)),[.94,1.03,1.12]),'roble',('claro','#8d6a42','#9a7549')[k%3],.07)
    P(torno([(.0005,.014),(.132,.014),(.132,.034),(.0005,.034)],32),'roble','#7c5b38')
    for y,r0 in((.045,.1485),(.235,.1685)):P(anillo([(r0,y-.013),(r0+.0035,y-.0125),(r0+.005,y+.0125),(r0+.0015,y+.013)],44),'hierro','hierro')
    for s in(1,-1):P(caja((0,.305,s*.166),(.05,.075,.016),None,.004),'roble','#8d6a42');P(aro(.012,.0035,16,7).en((0,.322,s*.176),rot(0,PI/2,0)),'hierro','hierro')
    soga(P,[(0,.322,.180),(.06,.30,.20),(.15,.20,.19),(.19,.10,.08),(.195,.06,-.04),(.16,.20,-.17),(.06,.30,-.20),(0,.322,-.180)],.007)
def cangrejo(P):
    """de roca: caparazón ancho y chato, pinzas desiguales y ocho patas dobladas. Mira a +z; ancho, 9 cm"""
    c='#5d2c20';c2='#8f4a2c';G=[]
    pr=[(.0,.0005,.0005),(.07,.50,.35),(.2,.83,.72),(.42,1.,1.),(.65,.93,.98),(.85,.66,.72),(.97,.38,.4),(1.,.0005,.0005)]
    for t,a,h in pr:
        fila=[];n=26
        for j in range(n):
            g=j*2*PI/n;ca,sa=math.cos(g),math.sin(g);bu=1+.05*math.sin(ca*9+t*5)*max(0,sa);fila.append((.037*a*np.sign(ca)*abs(ca)**.85,.009+(.0135 if sa>0 else .0085)*h*sa*bu,-.024+.050*t))
        G.append(fila)
    P(cose(G),'liso',c,.05,e=.18)
    for s in(1,-1):
        P(torno(suave([(.0005,-.004),(.0023,-.003),(.0020,.003),(.0031,.006),(.0030,.0095),(.0005,.0115)],2),10).en((s*.0135,.016,.021),rot(.5,0,-s*.25)),'liso','#1b120e')
        for k in range(4):
            z=.008-k*.0095;a=(.55-.42*k);L=(.030,.034,.033,.027)[k];d=A([s*math.cos(a),0,math.sin(a)]);p0=A([s*.030,.009,z]);p1=p0+d*L*.75+A([0,.017,0]);p2=p1+d*L*.62+A([0,-.013,0]);p3=p2+d*L*.42+A([0,-.015,0]);p3[1]=.0008
            P(tubo([p0,(p0+p1)/2,p1],[.0036,.0044,.0030],9,(0,0,1)),'liso',c2,.05,e=.2);P(tubo([p1,(p1+p2)/2,p2],[.0031,.0030,.0022],9,(0,0,1)),'liso',c,.05,e=.2);P(tubo([p2,(p2+p3)/2,p3],[.0023,.0016,.0003],8,(0,0,1)),'liso','#2e1a12',.05,e=.2)
        g=1.18 if s>0 else .9;p0=A([s*.027,.010,.017]);p1=p0+A([s*.016,.007,.012])*g;p2=p1+A([-s*.004,-.001,.014])*g;P(tubo([p0,(p0+p1)/2+A([0,.002,0]),p1],[.0042,.0056,.0048],10,(0,1,0)),'liso',c2,.05,e=.2)
        P(tubo([p1,p1+(p2-p1)*.5,p2,p2+A([-s*.003,0,.008])*g,p2+A([-s*.006,.001,.016])*g],A([.0045,.0078,.0082,.0050,.0008])*g,12,(0,1,0)),'liso',c2,.05,e=.2);P(tubo([p2+A([-s*.005,-.001,.000])*g,p2+A([-s*.0105,0,.007])*g,p2+A([-s*.0095,.001,.0155])*g],A([.0042,.0034,.0007])*g,10,(0,1,0)),'liso','#d8b48c',.04,e=.2)
def bola(P):P(torno(suave([(.0005,-.0125),(.0085,-.0095),(.0118,.0005),(.0085,.0095),(.0005,.0118)],3),14).en((.012,-.036,0)),'liso','#dfcba0',.04,e=.3)
if __name__=='__main__':
    P=Barco(1710)
    for f in(cana,anzuelo,corcho,piedra,lebrillo,balde,cangrejo,bola):
        with P.grupo(f.__name__):f(P)
    if len(sys.argv)>1:
        import ver
        ver.monta(P)
        for k,(n,ojo,ob,le) in enumerate((('cangrejo',(.10,.13,.17),(0,.005,.005),40),('balde',(.5,.6,.7),(0,.14,0),45),('corcho',(.0,.06,.2),(0,0,0),50),('cana',(.3,2.85,.35),(0,2.85,0),40))):
            import bpy
            for o in bpy.context.scene.objects:
                if o.type=='MESH':o.hide_render=o.name.split('.')[0]!=n
            ver.foto(f'/tmp/f/a{k}.png',ojo,ob,le,640,480)
    else:saca_barco(P,'aparejo_cana_b.glb',{},.25,('cangrejo',))
