"""Bajo cubierta en la urca: una bodega alta de costado a costado con la carga, el taller y la pólvora a popa, la cocina y el rancho un metro más
arriba a proa, el pañol de velas y cabos en el pico, y la cámara a popa. Lo que ya estaba bien medido en la balandra viene de muebles.py."""
from muebles import *
import muebles as MU
YS,YCAM,YR,ZR,ZA=-1.35,.80,-.35,4.6,-6.6;CHI=(1.62,6.62);MV=9.60
TALLER=(-.65,-1.20);RANCHO=(.35,2.0);CARGA=(-.65,1.45);CAMARA=(.44,-2.0)   # cuánto se corre cada juego de muebles (alto, z)
BOMBA_=(.62,-1.35);PEL=(-1.62,-.86,ZR+1.15)                                 # la bomba, al pie del palo mayor; y los peldaños de la bodega al rancho
largo_=lambda x,z:float(yc(x,z))-.045
def tumbado(P,x,y,z,r=.35,h=.95,ry=0.,col='roble'):barril(P,x,y,z-h/2,r,h,rot(PI/2)@rot(0,ry,0),False,col)
def fardo(P,x,y,z,t,ry=0.,col='lona',sem=0):
    """fardo de lana o paño: arpillera prieta con sus cabos cruzados, abombado entre cabo y cabo"""
    a,h,b=t;n=20;m=14;V=[]
    def g(u,v):return 1+.045*abs(math.sin(PI*u*3))**.7
    for i in range(m+1):
        w=-1+2*i/m;e=(1-abs(w)**7)**.5*.18+.82 if abs(w)<1 else .80;F=[]
        for k in range(n):
            t_=-2*PI*k/n;c,s=math.cos(t_),math.sin(t_);q=(abs(c)**5+abs(s)**5)**(-1/5);F.append((a/2*c*q*e*(1+.03*math.sin(k*2.1+i*.9+sem)),h/2+h/2*s*q*e*(1+.02*math.sin(k*1.3+i*1.7)),w*b/2*(1+.02*math.sin(k+sem))))
        V.append(F)
    with P.en((x,y,z),ry=ry):
        P(cose(V),'lona',col,.05)
        for w in(-.55,0,.55):
            p=[(a/2*c*q*1.005,h/2+h/2*s*q*1.005,w*b/2) for t_ in np.linspace(0,2*PI,29) for c,s in((math.cos(t_),math.sin(t_)),) for q in((abs(c)**5+abs(s)**5)**(-1/5),)];P(tubo(p,.011,6,(0,0,1)),'cabo','cabo2',.05,soga=.011)
        P(tubo([(0,h*1.005,-b/2*.99),(0,h*1.012,-b*.2),(0,h*1.012,b*.2),(0,h*1.005,b/2*.99)],.011,6),'cabo','cabo2',.05,soga=.011)
CAR=(-1.2,.75,1.2,3.05);BABOR=(2.18,-1.70,4.20);ESTRI=(-2.23,-1.75,4.10)
def bodega(P):
    x0,z0,x1,z1=CAR
    for x in(x0+.05,x1-.05):P(caja((x,YS+.045,(z0+z1)/2),(.10,.09,z1-z0),b=.014),'roble','oscura')
    for z in np.linspace(z0+.05,z1-.05,5):P(caja((0,YS+.035,z),(x1-x0-.2,.06,.10),b=.012),'roble','roble2',.08)
    for x in(x0-.10,x1+.10):
        for z in(z0+.15,(z0+z1)/2,z1-.15):P(torno([(.034,0),(.034,.008),(.014,.014)],12).en((x,YS,z)),'hierro','hierro');P(aro(.036,.008,18,7).en((x,YS+.040,z),rot(PI/2,.6*z,0)),'hierro','hierro')
    # puntales a los cuatro lados de la escotilla, con sus curvas arriba
    for x,z in PUN:
        P(barre([[x,y,z] for y in(YS,YS+.25,YS+.9,YS+1.39)],redondo(.17,.17,.035,2),(0,0,1),[1.2,1,1,1]),'roble','roble2',0.)
        with P.grupo('alto'):P(barre([[x,y,z] for y in(YS+1.392,1.0,1.75,float(yc(x,z))-.18)],redondo(.17,.17,.035,2),(0,0,1),[1,1,1,1.15]),'roble','roble2',0.)
        P(caja((x,YS+.05,z),(.30,.10,.30),b=.02),'roble','oscura')
        with P.grupo('alto'):[P(barre(curva([(x+s*.08,1.30,z),(x+s*.16,1.66,z),(x+s*.46,float(yc(x,z))-.24,z)],9),redondo(.10,.11,.014),(0,0,1)),'roble','costilla',.05) for s in(1,-1)]
        for y in(YS+.8,):P(torno([(.118,-.02),(.126,-.018),(.126,.018),(.118,.02)],4).en((x,y,z),rot(0,PI/4,0)),'hierro','hierro')
    # babor: pipas de vino tumbadas, a tresbolillo, calzadas y trincadas al costado
    xb,za,zb=BABOR;r=.345;n=6;pz=(zb-za)/n
    for i in range(n):
        z=za+pz*(i+.5)
        for j in range(2 if mp(z,YS+.3)>xb+4*r-.1 else 1):tumbado(P,xb+r+.72*j,YS+r+.035,z,r,.90,i*1.3+j,('roble','roble','claro','roble2')[(i+2*j)%4])
        if i in(0,1,2,4):tumbado(P,xb+r+.36,YS+r+.035+.60,z+.02,r,.90,i*.7,('roble2','roble')[i%2])
    for z in np.linspace(za+.22,zb-.22,2*n)[::1]:P(caja((xb+r+.36,YS+.022,z),(1.42,.044,.09),b=.008),'roble','oscura',.05)
    for i in range(n+1):
        z=za+pz*i
        if i%2==0:P(caja((xb-.02,YS+.06,min(max(z,za+.1),zb-.1)),(.10,.12,.16),rot(0,0,.35),.012),'roble','claro')
    for z in(za+pz*.5,za+pz*1.5,za+pz*2.5,za+pz*4.5):   # trincas: del suelo, por encima, al costado
        cx,cy=xb+r+.36,YS+r+.635;q=[(xb-.12,YS+.03,z+.24),(xb-.028,YS+r+.10,z+.24)]+[(cx+math.cos(t)*(r*.985+.02),cy+math.sin(t)*(r*.985+.02),z+.24) for t in np.linspace(2.85,.75,9)]+[(mp(z,YS+1.02)-.02,YS+1.02,z+.24)];P(aro(.036,.009,18,7).en(q[-1],rot(0,0,PI/2)),'hierro','hierro');P(tubo(curva(q,46),.015,7),'cabo','cabo',.05,soga=.015);P(aro(.036,.009,18,7).en(q[0],rot(PI/2)),'hierro','hierro')
    # estribor: cajones grandes, fardos de lana y sacos de grano
    xe,za,zb=ESTRI;R=np.random.default_rng(3)
    for z,l in((3.62,.92),(2.62,.92)):
        cajon(P,xe-.46,YS,z,(.90,.66,l),R.uniform(-.04,.04),('forro','claro')[int(z)%2]);cajon(P,xe-1.36,YS,z+.02,(.80,.60,l-.06),R.uniform(-.05,.05),'forro')
    cajon(P,xe-.58,YS+.675,3.60,(.72,.52,.76),.10,'claro');cajon(P,xe-.50,YS+.675,2.66,(.62,.44,.70),-.14,'roble');cajon(P,xe-1.34,YS+.62,3.10,(.62,.46,.66),.35,'claro')
    for i,(x,y,z,ry,c) in enumerate(((-.40,0,1.55,.02,'lona'),(-1.22,0,1.52,-.03,'lona2'),(-.42,0,.42,.03,'lona2'),(-1.24,0,.44,.0,'lona'),(-.72,.62,1.46,.06,'lona2'),(-.80,.62,.46,-.05,'lona'))):fardo(P,xe+x,YS+y,z,(.78,.62,1.04),ry,c,i)
    for i,(x,y,z,s,ry,tu) in enumerate(((-.34,0,-.52,1.08,.3,0),(-.86,0,-.46,1.10,1.4,0),(-1.36,0,-.55,1.05,2.2,0),(-.30,0,-1.02,1.10,.9,0),(-.82,0,-.98,1.05,3.0,0),(-1.34,0,-1.05,1.08,.2,0),(-.36,0,-1.50,1.02,1.9,0),(-.90,0,-1.50,1.06,2.7,0),(-.50,.47,-.92,1.0,.5,1.35),(-1.02,.48,-.78,1.0,2.0,1.3),(-.70,.47,-1.36,.98,1.2,1.4))):saco(P,xe+x,YS+y+(.10 if tu else 0),z,s,ry,tu)
    # estiba menuda y lo que hace falta para moverla: carretilla, palanca, gancho, romana colgada
    aduja(P,1.62,-1.30+.45,.24,5,.026,YS)
    with P.en((1.46,YS,.42)):carretilla(P)
    P(tubo([(-1.92,YS+.03,4.30),(-1.96,YS+1.30,4.52)],[.024,.020],9,(1,0,0)),'roble','claro')
    x,z=-1.42,PUN[3][1];y=.72   # la romana, en el puntal
    P(tubo([(x-.10,y+.40,z),(x-.34,y+.40,z)],.012,8),'hierro','hierro');P(tubo([(x-.32,y+.40,z),(x-.32,y+.24,z)],.006,6,(1,0,0)),'hierro','hierro');P(tubo([(x-.32,y+.22,z-.16),(x-.32,y+.225,z),(x-.32,y+.21,z+.55)],[.014,.013,.008],8),'hierro','hierro2');P(torno(suave([(.001,-.11),(.045,-.10),(.055,-.05),(.035,0),(.010,.02),(.010,.06)],2),14).en((x-.32,y+.14,z+.36)),'bronce','bronce')
    for s in(1,-1):P(tubo([(x-.32,y+.20,z-.14),(x-.32+s*.13,y-.12,z-.14)],.004,5),'cabo','cabo2')
    P(torno(suave([(.001,0),(.10,.006),(.15,.03),(.146,.034),(.10,.014),(.001,.010)],2),22).en((x-.32,y-.145,z-.14)),'cobre','cobre')
    # bajo el rancho: el agua de todos, en pipas acostadas, y la leña
    for i,x in enumerate((-2.9,-2.22,.02,.74,1.46,2.18,2.88)):tumbado(P,x,YS+.33,ZR+.66,.31,.86,i*.9,('roble','roble2')[i%2])
    for x in(-2.55,1.1):P(caja((x,YS+.02,ZR+.66),(1.6 if x<0 else 3.9,.04,.09),b=.008),'roble','oscura')
PUN=[(1.46,-.12),(-1.46,-.12),(1.46,3.92),(-1.46,3.92)]
def carretilla(P):
    """carretón de dos ruedas para llevar barriles"""
    for s in(1,-1):
        P(barre([[s*.20,.10,-.02],[s*.20,.55,-.20],[s*.24,1.12,-.42]],redondo(.05,.06,.012),(1,0,0)),'roble','claro',.05);P(torno([(.03,-.028),(.115,-.024),(.12,0),(.115,.024),(.03,.028)],20).en((s*.27,.12,-.03),rot(0,0,PI/2)),'roble','oscura');P(aro(.119,.008,24,6).en((s*.27,.12,-.03),rot(0,0,PI/2)),'hierro','hierro')
    for y,z in((.30,-.10),(.62,-.225),(.92,-.345)):P(caja((0,y,z),(.42,.06,.03),rot(-.40),.008),'roble','roble2')
    P(tubo([(-.30,.12,-.03),(.30,.12,-.03)],.018,9),'hierro','hierro');P(caja((0,.045,.10),(.40,.014,.26),b=.004),'hierro','hierro')
def cocina(P):
    """la mesa de trabajo, el horno al lado del fogón, y todo lo que cuelga: aquí se cocina para doce"""
    x,z=2.02,5.18;y=YR+.84;L=1.70
    for k in range(3):P(caja((x,y-.025,z+(k-1)*.215),(L,.05,.210),b=.010),'roble','claro',.06)
    for sx in(-L/2+.10,L/2-.10):
        for sz in(-.25,.25):P(caja((x+sx,YR+.40,z+sz),(.085,.80,.085),b=.012),'roble','roble2',.05)
    P(caja((x,y-.11,z-.25),(L-.2,.12,.03),b=.008),'roble','roble2');P(caja((x,y-.11,z+.25),(L-.2,.12,.03),b=.008),'roble','roble2');P(caja((x,YR+.20,z),(L-.16,.03,.56),b=.008),'roble','forro',.1)
    # debajo: barrica de harina abierta, cesto de cebollas y ollas grandes
    barril(P,x-.52,YR+.215,z,.20,.42,None,True,'claro');P(torno([(.165,0),(.165,.01),(.06,.045),(.001,.05)],20).en((x-.52,YR+.52,z)),'liso','crema',.02)
    cesto(P,x+.02,YR+.215,z,.23,.24);R=np.random.default_rng(14)
    for i in range(18):a=i*2.4;q=.045*math.sqrt(i);P(torno(suave([(.004,-.030),(.030,-.018),(.036,.006),(.016,.030),(.006,.050)],2),10).en((x+.02+q*math.cos(a),YR+.42+.02*(i%3)-.0035*i,z+q*math.sin(a)),rot(R.uniform(-.7,.7),0,R.uniform(-.7,.7))),'liso',('ocre','cuero','crema')[i%3],.10)
    P(torno(suave([(.001,0),(.13,.006),(.175,.07),(.18,.20),(.165,.25),(.185,.262),(.180,.270),(.155,.262),(.165,.10),(.12,.03),(.001,.024)],2),26).en((x+.52,YR+.215,z)),'cobre','cobre')
    # encima: tabla con el pescado a medio limpiar, cuchillo, pan, cuenco, mortero, jarra
    t=y;P(caja((x-.30,t+.014,z+.02),(.52,.028,.32),rot(0,.08,0),.006),'roble','roble',.05)
    pez(P,(x-.36,t+.055,z+.05),.42,.12);pez(P,(x-.24,t+.055,z-.06),.36,-.05)
    P(cose([[(a,t+.030,b) for a,b in((x+.02,z-.14),(x+.045,z-.14),(x+.050,z+.08),(x+.035,z+.12))][::1] and [(x+.02,t+.0295+d,z-.14),(x+.052,t+.0295+d,z-.14),(x+.050,t+.0295+d,z+.06),(x+.030,t+.0295+d,z+.12)] for d in(0,.0025)]),'hierro','plomo');P(tubo([(x+.036,t+.036,z-.14),(x+.036,t+.036,z-.25)],[.012,.014],9),'roble','oscura')
    P(torno(suave([(.001,0),(.07,.004),(.115,.055),(.125,.085),(.118,.086),(.105,.055),(.06,.012),(.001,.010)],2),24).en((x+.28,t,z+.06)),'roble','roble2');P(torno([(.108,.062),(.05,.085),(.001,.09)],18).en((x+.28,t,z+.06)),'liso','crema',.03)
    P(torno(suave([(.001,0),(.05,.0),(.058,.02),(.045,.03),(.062,.09),(.066,.11),(.056,.11),(.048,.05),(.001,.045)],2),18).en((x+.58,t,z-.10)),'bronce','bronce');P(tubo([(x+.58,t+.055,z-.10),(x+.62,t+.20,z-.07)],[.020,.014],9,(0,0,1)),'bronce','bronce')
    P(torno(suave([(.001,0),(.05,.003),(.075,.06),(.055,.14),(.042,.17),(.052,.195),(.046,.195),(.001,.18)],2),18).en((x+.66,t,z+.14)),'liso','teja');P(tubo(curva([(x+.70,t+.17,z+.16),(x+.76,t+.16,z+.19),(x+.77,t+.10,z+.20),(x+.725,t+.06,z+.18)],9),.010,7),'liso','teja')
    for i in range(3):P(torno(suave([(.001,-.002),(.070,.004),(.085,.030),(.06,.062),(.001,.072)],2),16,.72).en((x+.42+.03*i,t+.002+.055*(i==2),z-.17+.17*(i%2)),rot(0,i*1.1,0)),'liso','ocre',.05) if i<2 else None
    # barra colgada de los baos, con cazos, sartenes, ristras de ajos y jamones
    yb=float(yc(x,z))-.62;P(tubo([(x-.85,yb,z),(x+.85,yb,z)],.018,10),'hierro','hierro')
    for s in(-.8,.8):P(tubo([(x+s,yb,z),(x+s,float(yc(x+s,z))-.10,z)],.009,7,(0,0,1)),'hierro','hierro')
    for i,(a,q) in enumerate(((-.66,.12),(-.38,.09),(-.12,.14))):
        p=A([x+a,yb-.02,z]);P(tubo(curva([p+A([0,.05,.0]),p+A([0,.0,.024]),p-A([0,.03,0])],7),.005,6),'hierro','hierro');P(barre([p-A([0,.03,0]),p-A([0,.20,.0]),p-A([0,.31,.01])],redondo(.020,.008,.003),(1,0,0)),'hierro','hierro');P(torno(suave([(.001,0),(q*.8,.003),(q,.03+.05*(i==1)),(q*.96,.032+.05*(i==1)),(q*.75,.010),(.001,.008)],2),22).en(p-A([0,.31+q,.012]),rot(PI/2)),'cobre' if i!=2 else 'hierro','cobre' if i!=2 else 'negro')
    for a in(.18,.44):P(tubo([(x+a,yb,z),(x+a,yb-.12,z)],.005,6,(0,0,1)),'cabo','cabo2');P(torno(suave([(.004,-.42),(.050,-.40),(.085,-.32),(.080,-.20),(.045,-.08),(.022,-.03),(.024,.0),(.006,.01)],3),14,.72).en((x+a,yb-.12,z),rot(0,a*3,.06)),'liso','cuero',.06)
    for k in range(10):P(torno(suave([(.004,-.035),(.030,-.02),(.032,.006),(.012,.026),(.004,.045)],2),9).en((x+.70+.030*math.cos(k*2.2),yb-.10-.045*k,z+.030*math.sin(k*2.2)),rot(.5*math.sin(k*2.2),0,.5*math.cos(k*2.2))),'liso','crema',.08)
    P(tubo([(x+.70,yb,z),(x+.70,yb-.56,z)],.007,6,(0,0,1)),'cabo','cabo2')
    # estribor, contra el costado: los víveres
    for i,(a,b,h) in enumerate(((-2.62,5.02,.74),(-3.18,5.12,.74),(-2.95,5.62,.66))):barril(P,a,YR,b,.27,h,None,False,('roble','claro','roble2')[i],i*1.3)
    P(torno([(.018,-.03),(.018,.05),(.012,.055)],10).en((-2.40,YR+.14,5.20),rot(-PI/2)@rot(0,0,.6)),'bronce','bronce')
    for q in((-2.32,5.66,.95,.3),(-2.56,6.02,.9,1.7)):saco(P,q[0],YR,q[1],q[2],q[3])
    saco(P,-3.10,YR+.75,5.10,.7,1.2,0.);cesto(P,-2.62,YR+.745,5.02,.20,.18)
    for i in range(8):P(torno([(.031*math.sin(t),.033-.031*math.cos(t)) for t in np.linspace(.05,PI-.05,8)],10).en((-2.62+.09*math.cos(i*2.4)*(i>0),YR+.86+.012*(i%2),5.02+.09*math.sin(i*2.4)*(i>0))),'liso',('rojo','verde','ocre')[i%3],.12)
def pez(P,o,L,ry):
    K_=[(.0,.004,.006),(.05,.022,.030),(.18,.034,.055),(.40,.034,.060),(.65,.020,.038),(.84,.007,.014),(.90,.004,.030),(1.0,.002,.060)];t=np.arange(12)*2*PI/12
    with P.en(o,rot(0,ry,0)):
        P(cose([[(L*(k-.5),math.sin(w)*a*.9,math.cos(w)*b) for w in t] for k,a,b in K_]),'liso','plomo',.08);P(torno([(.006,0),(.006,.002),(.001,.003)],8).en((-L*.43,.026,.012)),'liso','negro',0)
def cesto(P,x,y,z,r,h):
    with P.en((x,y,z)):
        P(torno([(r*.72,0),(r*.72,.02),(.001,.022)],22),'cabo','cabo2');n=22
        for j in range(int(h/.022)):
            q=r*(.74+.26*(j*.022/h)**.7);P(tubo([(q*(1+.022*(-1)**(k+j))*math.cos(k*2*PI/n),.012+j*.022,q*(1+.022*(-1)**(k+j))*math.sin(k*2*PI/n)) for k in range(n+1)],.0125,6),'cabo',('cabo2','cabo')[j%2],.08)
        P(aro(r*1.0,.017,30,7).en((0,h,0)),'cabo','cabo2',soga=.016)
        for s in(1,-1):w=np.linspace(0,PI,9);P(tubo([(s*(r+.012+.03*math.sin(q)),h+.055*math.sin(q),.07*math.cos(q)) for q in w],.011,6,(1,0,0)),'cabo','cabo2')
def barandas(P):
    """el borde del rancho sobre la bodega: balaustres, pasamanos y el paso de los peldaños"""
    pf=suave([(.040,0),(.045,.02),(.038,.15),(.026,.19),(.024,.26),(.036,.42),(.030,.56),(.022,.68),(.034,.74),(.036,.80)],3);z=ZR+.05;w=pisor(ZR)-.02;a,b,z2=PEL
    P(caja((0,YR-.11,ZR+.02),(2*w,.22,.10),b=.014),'roble','oscura') if False else None
    for x0,x1 in((-w,a-.06),(b+.06,w)):
        P(caja(((x0+x1)/2,YR-.10,ZR+.02),(x1-x0,.20,.10),b=.014),'roble','oscura');P(barre([[x,YR+.84,z] for x in np.linspace(x0,x1,5)],redondo(.092,.056,.022,2),(0,1,0)),'roble','claro',.03);n=max(2,int((x1-x0)/.26))
        for i in range(n+1):P(torno(pf,13).en((x0+.05+(x1-x0-.1)*i/n,YR,z)),'roble','regala',.05)
    for x in(a-.05,b+.05):
        for q in np.linspace(ZR+.32,z2-.03,4):P(torno(pf,12).en((x,YR,q)),'roble','regala',.04)
        P(barre([[x,YR+.84,q] for q in np.linspace(ZR+.02,z2+.04,5)],redondo(.080,.050,.018,2)),'roble','claro',.03);P(caja((x,YR-.03,(z2+ZR)/2),(.07,.12,z2-ZR),b=.012),'roble','oscura');P(caja((x,(YS+YR)/2-.03,(z2+ZR)/2),(.035,YR-YS-.06,z2-ZR-.02),b=.008,eje=2),'roble','forro',.05)
    P(caja(((a+b)/2,(YS+YR)/2-.02,z2+.015),(b-a+.10,YR-YS-.04,.035),b=.008),'roble','forro',.05)
    # pies derechos bajo el borde y mamparo del fondo, detrás de las pipas del agua
    for x in(-w+.25,-1.90,-.58,1.10,w-.25):P(caja((x,(YS+YR)/2-.10,ZR+.03),(.13,YR-YS-.20,.13),b=.016),'roble','roble2',.05)
    m=pisor(ZR+1.2)
    n=round(2*m/.19)
    for i in range(n):x=-m+2*m*(i+.5)/n;lo=fondo_(abs(x)+.09,ZR+1.20,YS);P(caja((x,(lo+YR)/2-.02,ZR+1.20),(2*m/n-.004,YR-lo-.05,.04),b=.008,eje=1),'roble','forro',.1) if YR-lo>.12 else None
def pinzote_caña(P):
    """la caña entra por la limera y barre por debajo del techo de la cámara; el pinzote, que atraviesa la cubierta, la lleva de lado a lado"""
def forro_popa(P):
    """el espejo por dentro: tablas, las dos ventanas con sus cortinillas y la limera"""
    R=rot(-.10,0,0);y0=YCAM+.02;zi=lambda y:tz(y)+.085
    def tabla(x0,x1,a,b,col='roble'):
        if x1-x0>.03:P(caja(((x0+x1)/2,(a+b)/2,zi((a+b)/2)),(x1-x0-.004,(b-a-.004)/math.cos(.10),.030),R,.007,0),'roble',col,.08)
    w=lambda y:max(tw(y)-.10,.02)
    for a,b in zip(np.linspace(y0,1.42,5)[:-1],np.linspace(y0,1.42,5)[1:]):tabla(-w(a),w(a),a,b,'roble2')
    e=[None]+[q for x in VX for q in(x-.36,x+.36)]+[None]
    for a,b in zip(np.linspace(1.42,2.38,6)[:-1],np.linspace(1.42,2.38,6)[1:]):
        for k in range(0,len(e),2):tabla(-w(a) if e[k] is None else e[k],w(a) if e[k+1] is None else e[k+1],a,b)
    for a,b in((2.38,2.55),(2.55,2.72),(3.22,3.40),(3.40,3.62)):tabla(-w(a),w(a),a,b)
    for a,b in((2.72,2.89),(2.89,3.05),(3.05,3.22)):tabla(-w(a),LIM[0],a,b);tabla(LIM[1],w(a),a,b)
    for sx in VX:
        z=tz(VY)+.055
        for dx in(-.107,.107):P(caja((sx+dx,VY,z),(.024,.94,.026),R,b=.006),'pintada','crema')
        for dy in(-.28,-.093,.093,.28):P(caja((sx,VY+dy,tz(VY+dy)+.055),(.66,.022,.024),b=.006),'pintada','crema')
        for d in(-.365,.365):P(caja((sx+d,VY,z+.045),(.085,1.10,.06),R,b=.014),'roble','oscura')
        for d in(-.54,.54):P(caja((sx,VY+d,tz(VY+d)+.105),(.84,.075,.075),b=.014),'roble','oscura')
        for s in(1,-1):
            G=[[(sx+s*(.33-.11*k*(.35+.65*abs(2*q-1)**1.3)),VY+.48-.92*q,tz(VY+.48-.92*q)+.135+.014*math.sin(k*19)) for k in np.linspace(0,1,15)] for q in np.linspace(0,1,14)];P(lamina(A(G),.006),'lana','rojo',.02)
        P(tubo([(sx-.40,VY+.495,tz(VY+.495)+.14),(sx+.40,VY+.495,tz(VY+.495)+.14)],.010,9),'bronce','bronce')
def frente_dentro(P):
    """el frente del alcázar, visto desde la cámara"""
    w=mp(ZA-.05,2.7);top=lambda x,z:float(yq(x,z))-.06
    for a,b in((-w,-.53),(.53,w)):
        n=round((b-a)/.17)
        for i in range(n):
            x0,x1=a+(b-a)*i/n,a+(b-a)*(i+1)/n;m=(x0+x1)/2
            tr=((1.62+YF,top(m,ZA)),) if not .98<abs(m)<1.46 else ((1.62+YF,2.00+YF),(2.46+YF,top(m,ZA)))
            for lo,hi in tr:P(caja((m,(lo+hi)/2,ZA-.048),(x1-x0-.004,hi-lo,.026),b=.007,eje=1),'roble','roble',.08)
    P(caja((0,1.60+YF,ZA-.06),(2*w,.10,.06),b=.014),'roble','oscura')
    # de ahí para abajo, el mamparo que separa la cámara de la bodega: tablas de pie por las dos caras
    w=mp(ZA,.9);n=round(2*w/.19)
    for i in range(n):
        x=-w+2*w*(i+.5)/n;tablon(P,x-w/n+.002,x+w/n-.002,ZA-.02,YS,1.60+YF,YS)
    for y in(-.85,.25,1.35):
        ww=mp(ZA,y)-.04
        for s in(1,-1):
            if s<0 and y<YCAM+.1:continue
            P(caja((0,y,ZA-.02+s*.038),(2*ww,.10,.030),b=.008),'roble','roble2',.04)
FARS=dict(farolA=(-1.0,-10.6,MESETA,0),farolB=(-1.55,-2.6,0,.62),farolC=(-1.35,7.05,0,0),farolD=(1.35,-4.75,0,.62),farolE=(1.46,4.35,0,.30),farolF=(-1.75,1.6,0,.75))
FAROLES={k:(x,float(yc(x,z))-.195+d-b,z) for k,(x,z,d,b) in FARS.items()}
def silla(P,x,y,z,ry):
    with P.en((x,y,z),ry=ry):
        for i in range(3):P(caja(((i-1)*.142,.455,0),(.138,.032,.42),b=.007),'roble','roble2',.06)
        P(barre([[u,.482+.018*(1-(u/.2)**2),0] for u in np.linspace(-.18,.18,7)],redondo(.34,.034,.014),(0,0,1)),'lana','rojo',.03)
        for sx in(-.18,.18):
            P(torno(suave([(.018,0),(.024,.02),(.018,.10),(.026,.17),(.020,.30),(.024,.44)],2),12).en((sx,0,.17)),'roble','oscura');P(barre([[sx,0,-.18],[sx,.44,-.18],[sx,.98,-.27]],redondo(.038,.042,.010),(1,0,0)),'roble','oscura')
        for h,q in((.62,-.205),(.78,-.232),(.94,-.262)):P(barre([[u,h+.012*(1-(u/.18)**2),q-.015*(1-(u/.18)**2)] for u in np.linspace(-.18,.18,7)],redondo(.016,.075,.006),(0,1,0)),'roble','roble2',.05)
        for h in(.14,.27):P(tubo([(-.18,h,.17),(.18,h,.17)],.010,7),'roble','oscura');[P(tubo([(s,h+.03,.17),(s,h+.03,-.18)],.010,7),'roble','oscura') for s in(-.18,.18)]
def cartas_enrolladas(P):
    """casillero de cartas náuticas en la banda de babor, y el brasero que calienta la cámara"""
    z0,z1=-11.15,-10.15;x=min(mp(z0,YCAM+.05),mp(z1,YCAM+.95),mp(z0,YCAM+.9))-.24;y=YCAM;an=math.atan2(mp(z1,1.4)-mp(z0,1.4),z1-z0)
    with P.en((x-.05,y,(z0+z1)/2),ry=an):
        for i in range(4):P(caja((0,.06+.30*i,0),(.44,.028,.94),b=.007),'roble','roble2')
        for i in range(4):P(caja((0,.50,-.46+.3067*i),(.44,.94,.028),b=.007),'roble','roble2' if i%3 else 'oscura')
        r=np.random.default_rng(8)
        for i in range(3):
            for j in range(3):
                for k in range(int(r.integers(1,4))):P(torno([(.026,-.24),(.030,-.24),(.030,.24),(.026,.24)],13).en((-.03+r.uniform(-.03,.03),.076+.034+.30*j+(.058 if k==2 else 0),-.3067+.3067*i+(-.05 if k==0 else .05 if k==1 else 0)),rot(0,0,PI/2)),'liso',('papel','crema','lona')[k],.07)
        P(caja((0,.985,0),(.48,.034,.98),b=.010),'roble','oscura')
    with P.en((1.75,YCAM,-7.35)):
        for t in np.linspace(0,2*PI,4)[:-1]:P(tubo([(.13*math.cos(t),.34,.13*math.sin(t)),(.17*math.cos(t),.16,.17*math.sin(t)),(.23*math.cos(t),0,.23*math.sin(t))],[.012,.012,.017],8),'hierro','hierro')
        P(torno(suave([(.001,.30),(.12,.305),(.19,.36),(.225,.42),(.25,.425),(.25,.437),(.215,.434),(.18,.375),(.11,.325),(.001,.32)],2),28),'cobre','cobre');r=np.random.default_rng(4)
        for i in range(34):a=i*2.4;q=.028*math.sqrt(i);P(torno([(.001,-.02),(.022,-.012),(.026,.004),(.014,.020),(.001,.024)],7).en((q*math.cos(a),.385+.02*r.random(),q*math.sin(a)),rot(r.random()*6,r.random()*6,0),r.uniform(.7,1.2)),'luz' if i%3==0 else 'liso','rojo' if i%3==0 else 'negro',.2)
def interior(P):
    with P.grupo('interior'):
        solado(P,ZA+.02,ZR+1.2,YS,piso);solado(P,-13.0,ZA-.0,YCAM,pisoc,None,6);solado(P,ZR+.02,12.0,YR,pisor,(PEL[0],PEL[1],PEL[2]),5,1)
        yA=float(yc(0,ESC_[2]));escala(P,ESC_[2],yA,ESC_[3]-.05,YS,15)
        yA=float(yc(0,PRO[3]));escala(P,PRO[3]-.02,yA,PRO[2]+.03,YR,11,.60,0,.13)
        yA=float(yc(0,ZA));escala(P,ZA-.02,yA,-7.85,YCAM,7,.80)
        escala(P,PEL[2],YR,ZR,YS,6,.72,(PEL[0]+PEL[1])/2,.21)
        frente_dentro(P);forro_popa(P);barandas(P);bodega(P);cocina(P)
        w=mp(MV,1.1);pared(P,(-w,MV),(w,MV),lambda x,z:fondo_(x,z,YR),lambda x,z:largo_(x,z)-.12,(.52+w,1.28+w),tr=(-.0,1.35),alto=1.95,Y=YR)
        with marco_en(P,*TALLER):banco(P);tablas_de_obra(P);polvora(P)
        with marco_en(P,*RANCHO):fogon(P);loza(P);rancho(P);velas(P)
        with marco_en(P,.44,-2.95):banco_popa(P)
        with marco_en(P,.44,-2.75):camara_centro(P)
        with marco_en(P,.44,-1.35):cama(P)
        for x,z,ry in((-.98,-11.15,1.75),(.98,-11.45,-1.4)):silla(P,x,YCAM,z,ry)
        cartas_enrolladas(P)
        with marco_en(P,.44,-.35):aparador(P)
        with marco_en(P,.44,-2.55):arcon(P)
        with marco_en(P,.44,-1.60):armero(P)
        with marco_en(P,.44,ZA+5.4),P.en((2.86,.36+.70+.66,-5.4-.075+3.29)):percha(P)
        with P.en((BOMBA_[0]-MU.BOMBA_[0],YS+.70,BOMBA_[1]-MU.BOMBA_[1])):bomba(P)
        # el trinquete, en el rancho, y la mesana, en la cámara
        for z,y0,h,r in((ZT,YR,2.7,.225),(ZE,YCAM,2.55,.155)):
            P(tubo([[0,y0-.05,z],[0,y0+.6,z],[0,y0+1.378,z],[0,y0+1.39,z]],[r,r,r,r-.01],26,(0,0,1)),'roble','palo',0,.8);P.g='alto';P(tubo([[0,y0+1.391,z],[0,y0+1.40,z],[0,float(yc(0,z))+(MESETA if z<ZA else 0),z]],[r-.01,r,r],26,(0,0,1)),'roble','palo',0,.8);P.g='interior'
            P(torno(suave([(r+.15,0),(r+.15,.09),(r+.08,.13),(r+.02,.135)],2),26).en((0,y0,z)),'roble','oscura')
            for y in(.55,1.15):P(torno([(r-.002,-.03),(r+.014,-.028),(r+.014,.028),(r-.002,.03)],28).en((0,y0+y,z)),'hierro','hierro')
        # coyes enrollados a lo largo del costado de la bodega
        for i,z in enumerate((-3.6,-2.9,-.7,.05,.8,1.55,2.3)):
            for s in(1,-1):
                x=s*(mp(z,1.15)-.10)
                if s<0 and z<-2.5:continue
                P(torno([(.012,-.09),(.015,0),(.011,.012)],9).en((x,1.17,z),rot(0,0,s*(PI/2-.3))),'roble','claro');madeja(P,x-s*.05,1.15,z,.085+.01*(i%2),.42+.05*(i%3),5,g=.013)
    with P.grupo('mecha'):   # el resto del palo mayor, bajo cubierta. Aparte: se quita de en medio al darle a la bomba
        yt=YS+1.39;P(tubo([[0,YS-.05,ZM],[0,-.4,ZM],[0,yt-.012,ZM],[0,yt,ZM]],[.24,.24,.24,.230],26,(0,0,1)),'roble','palo',0,.8);[P(torno([(r-.0035,yt-.0005),(r,yt+.0012),(r+.0035,yt-.0005)],26).en((0,0,ZM)),'roble','roble2',0) for r in(.028,.060,.092,.122,.15,.178,.205)]
        P.g='alto';P(tubo([[0,yt+.003,ZM],[0,yt+.01,ZM],[0,1.0,ZM],[0,float(yc(0,ZM)),ZM]],[.23,.24,.24,.24],26,(0,0,1)),'roble','palo',0,.8);P.g='mecha'
        P(torno(suave([(.40,0),(.40,.10),(.33,.14),(.26,.145)],2),26).en((0,YS,ZM)),'roble','oscura')
        for y in(YS+.55,YS+1.16):P(torno([(.238,-.03),(.254,-.028),(.254,.028),(.238,.03)],28).en((0,y,ZM)),'hierro','hierro')
    for g,o in FAROLES.items():
        with P.grupo(g):y0=o[1];P(tubo(curva([(o[0],y0+.012,o[2]),(o[0]+.016,y0-.004,o[2]),(o[0],y0-.020,o[2])],7),.005,6),'hierro','hierro');P(tubo([(o[0],y0-.012,o[2]),(o[0],y0-.12,o[2])],.0045,6,(0,0,1)),'hierro','hierro');farol(P,o[0],y0-.12-.42,o[2],1.,True)
    with P.grupo('interior'):
        for g,o in FAROLES.items():b=FARS[g][3];P(torno([(.020,0),(.024,.006),(.010,.014)],10).en((o[0],o[1]+.008+b,o[2]),rot(PI)),'hierro','hierro');b and P(tubo([(o[0],o[1]+.004,o[2]),(o[0],o[1]+b+.004,o[2])],.0045,6,(0,0,1)),'hierro','hierro')
