"""Bajo cubierta en la fragata, por pisos. En la batería: a popa la cámara, y bajo el castillo el fogón. Debajo, el entrepuente: el pañol de armas, el
camarote, la carpintería, el rancho, el cirujano y las velas. Y abajo del todo, la bodega con la bomba, la carga, el agua y la santabárbara.
Cada piso es un grupo: 'camara', 'entre' e 'interior'. Lo que ya estaba bien medido viene de muebles.py."""
from muebles import *
import muebles as MU,cubierta as CU
CHI=CU.CHI
from forma import YS,YE,ZA,pisoe
from contextlib import contextmanager
YC_=lambda x,z:float(yc(x,z))
BOMBA_=(.62,-2.15);DZB=.65                       # la bomba, al pie del palo mayor; lo que se corre la carga
ZSB=-7.45;ZCO=9.66                               # mamparo de la santabárbara, y sitio del fogón
TAB_=(-3.3,.28);XT=1.35;ZE=(-11.35,-7.25)         # tabiques de los camarotes de popa
CIR=(.66,8.35,11.45);MVE=12.0                     # el cirujano: tabique, y de dónde a dónde; mamparo del pañol de velas
MESAS=[(s,z) for z in(-.95,1.55,3.75) for s in(1,-1)]
@contextmanager
def suelo_en(y):
    """los muebles que se miden desde el suelo de la bodega, en otro piso"""
    a=globals()['YS'],MU.YS;globals()['YS']=MU.YS=y
    try:yield
    finally:globals()['YS'],MU.YS=a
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
CAR=(-1.2,-.10,1.2,2.20);BABOR=(1.60,-2.35,4.10);ESTRI=(-1.60,-1.55,4.25)
def bodega(P):
    x0,z0,x1,z1=CAR
    for x in(x0+.05,x1-.05):P(caja((x,YS+.045,(z0+z1)/2),(.10,.09,z1-z0),b=.014),'roble','oscura')
    for z in np.linspace(z0+.05,z1-.05,5):P(caja((0,YS+.035,z),(x1-x0-.2,.06,.10),b=.012),'roble','roble2',.08)
    for x in(x0-.10,x1+.10):
        for z in(z0+.15,(z0+z1)/2,z1-.15):P(torno([(.034,0),(.034,.008),(.014,.014)],12).en((x,YS,z)),'hierro','hierro');P(aro(.036,.008,18,7).en((x,YS+.040,z),rot(PI/2,.6*z,0)),'hierro','hierro')
    # puntales a los cuatro lados de la escotilla, con sus curvas arriba
    for x,z in PUN:
        P(barre([[x,y,z] for y in(YS,YS+.25,YS+.9,YS+1.39)],redondo(.17,.17,.035,2),(0,0,1),[1.2,1,1,1]),'roble','roble2',0.)
        with P.grupo('entre'):P(barre([[x,y,z] for y in(YS+1.392,YS+1.5,YS+1.7,YE-.10)],redondo(.17,.17,.035,2),(0,0,1),[1,1,1,1.15]),'roble','roble2',0.)
        P(caja((x,YS+.05,z),(.30,.10,.30),b=.02),'roble','oscura')
        with P.grupo('entre'):[P(barre(curva([(x+s*.08,YE-.62,z),(x+s*.16,YE-.34,z),(x+s*.46,YE-.17,z)],9),redondo(.10,.11,.014),(0,0,1)),'roble','costilla',.05) for s in(1,-1)]
        for y in(YS+.8,):P(torno([(.118,-.02),(.126,-.018),(.126,.018),(.118,.02)],4).en((x,y,z),rot(0,PI/4,0)),'hierro','hierro')
    # babor: pipas de vino tumbadas, a tresbolillo, calzadas y trincadas al costado
    xb,za,zb=BABOR;r=.345;n=6;pz=(zb-za)/n
    for i in range(n):
        z=za+pz*(i+.5)
        for j in range(2 if mp(z,YS+.3)>xb+4*r-.04 else 1):tumbado(P,xb+r+.72*j,YS+r+.035,z,r,.90,i*1.3+j,('roble','roble','claro','roble2')[(i+2*j)%4])
        if i in(0,1,2,4):tumbado(P,xb+r+.36,YS+r+.035+.60,z+.02,r,.90,i*.7,('roble2','roble')[i%2])
    for z in np.linspace(za+.22,zb-.22,2*n)[::1]:P(caja(((xb-.03+min(xb+1.36,mp(z+.05,YS)-.03))/2,YS+.022,z),(min(xb+1.36,mp(z+.05,YS)-.03)-xb+.03,.044,.09),b=.008),'roble','oscura',.05)
    for i in range(n+1):
        z=za+pz*i
        if i%2==0:P(caja((xb-.02,YS+.06,min(max(z,za+.1),zb-.1)),(.10,.12,.16),rot(0,0,.35),.012),'roble','claro')
    for z in(za+pz*.5,za+pz*1.5,za+pz*2.5,za+pz*4.5):   # trincas: del suelo, por encima, al costado
        cx,cy=xb+r+.36,YS+r+.635;q=[(xb-.12,YS+.03,z+.24),(xb-.028,YS+r+.10,z+.24)]+[(cx+math.cos(t)*(r*.985+.02),cy+math.sin(t)*(r*.985+.02),z+.24) for t in np.linspace(2.85,.75,9)]+[(mp(z,YS+1.02)-.02,YS+1.02,z+.24)];P(aro(.036,.009,18,7).en(q[-1],rot(0,0,PI/2)),'hierro','hierro');P(tubo(curva(q,46),.015,7),'cabo','cabo',.05,soga=.015);P(aro(.036,.009,18,7).en(q[0],rot(PI/2)),'hierro','hierro')
    # estribor: cajones grandes, fardos de lana y sacos de grano
    xe,za,zb=ESTRI;R=np.random.default_rng(3)
    for z,l in((3.72,.92),(2.74,.92)):cajon(P,xe-(.35 if z>3 else .44),YS,z,((.66 if z>3 else .84),.66,l),R.uniform(-.04,.04),('forro','claro')[int(z)%2])
    cajon(P,xe-.72,YS+.675,3.70,(.86,.52,.80),.05,'claro');cajon(P,xe-.66,YS+.675,2.78,(.70,.44,.72),-.08,'roble')
    for i,(x,y,z,ry,c) in enumerate(((-.72,0,1.66,.02,'lona'),(-.74,0,.56,.03,'lona2'),(-.98,.62,1.70,.05,'lona2'),(-1.02,.62,.60,-.04,'lona'))):fardo(P,xe+x,YS+y,z,(.78,.62,1.04),ry,c,i)
    for i,(x,y,z,s,ry,tu) in enumerate(((-.32,0,-.42,1.08,.3,0),(-.84,0,-.38,1.06,1.4,0),(-.30,0,-.94,1.10,.9,0),(-.80,0,-.90,1.05,3.0,0),(-.34,0,-1.42,1.04,1.9,0),(-.80,0,-1.40,1.0,2.7,0),(-.42,.47,-.72,1.0,.5,1.35),(-.86,.48,-.60,1.0,2.0,1.3),(-.56,.47,-1.26,.98,1.2,1.4))):saco(P,xe+x,YS+y+(.10 if tu else 0),z,s,ry,tu)
    # estiba menuda y lo que hace falta para moverla: carretilla, palanca, gancho, romana colgada
    aduja(P,.95,-1.30,.24,5,.026,YS)
    with P.en((-.95,YS,-1.85),ry=2.6):carretilla(P)
    
    x,z=-1.20,PUN[3][1];y=YS+1.13   # la romana, en el puntal
    P(tubo([(x-.10,y+.40,z),(x-.34,y+.40,z)],.012,8),'hierro','hierro');P(tubo([(x-.32,y+.40,z),(x-.32,y+.24,z)],.006,6,(1,0,0)),'hierro','hierro');P(tubo([(x-.32,y+.22,z-.16),(x-.32,y+.225,z),(x-.32,y+.21,z+.55)],[.014,.013,.008],8),'hierro','hierro2');P(torno(suave([(.001,-.11),(.045,-.10),(.055,-.05),(.035,0),(.010,.02),(.010,.06)],2),14).en((x-.32,y+.14,z+.36)),'bronce','bronce')
    for s in(1,-1):P(tubo([(x-.32,y+.20,z-.14),(x-.32+s*.13,y-.12,z-.14)],.004,5),'cabo','cabo2')
    P(torno(suave([(.001,0),(.10,.006),(.15,.03),(.146,.034),(.10,.014),(.001,.010)],2),22).en((x-.32,y-.145,z-.14)),'cobre','cobre')
PUN=[(1.30,-.34),(-1.30,-.34),(1.30,2.92),(-1.30,2.92)]
def carretilla(P):
    """carretón de dos ruedas para llevar barriles"""
    for s in(1,-1):
        P(barre([[s*.20,.10,-.02],[s*.20,.55,-.20],[s*.24,1.12,-.42]],redondo(.05,.06,.012),(1,0,0)),'roble','claro',.05);P(torno([(.03,-.028),(.115,-.024),(.12,0),(.115,.024),(.03,.028)],20).en((s*.27,.12,-.03),rot(0,0,PI/2)),'roble','oscura');P(aro(.119,.008,24,6).en((s*.27,.12,-.03),rot(0,0,PI/2)),'hierro','hierro')
    for y,z in((.30,-.10),(.62,-.225),(.92,-.345)):P(caja((0,y,z),(.42,.06,.03),rot(-.40),.008),'roble','roble2')
    P(tubo([(-.30,.12,-.03),(.30,.12,-.03)],.018,9),'hierro','hierro');P(caja((0,.045,.10),(.40,.014,.26),b=.004),'hierro','hierro')
def cocina(P,YR):
    """la mesa de trabajo, el horno al lado del fogón, y todo lo que cuelga: aquí se cocina para doce"""
    x,z=1.42,5.20;y=YR+.84;L=1.50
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
    yb=YR+1.70;P(tubo([(x-.85,yb,z),(x+.85,yb,z)],.018,10),'hierro','hierro')
    for s in(-.8,.8):P(tubo([(x+s,yb,z),(x+s,float(yc(x+s,z))+MEC-.08,z)],.009,7,(0,0,1)),'hierro','hierro')
    for i,(a,q) in enumerate(((-.66,.12),(-.38,.09),(-.12,.14))):
        p=A([x+a,yb-.02,z]);P(tubo(curva([p+A([0,.05,.0]),p+A([0,.0,.024]),p-A([0,.03,0])],7),.005,6),'hierro','hierro');P(barre([p-A([0,.03,0]),p-A([0,.20,.0]),p-A([0,.31,.01])],redondo(.020,.008,.003),(1,0,0)),'hierro','hierro');P(torno(suave([(.001,0),(q*.8,.003),(q,.03+.05*(i==1)),(q*.96,.032+.05*(i==1)),(q*.75,.010),(.001,.008)],2),22).en(p-A([0,.31+q,.012]),rot(PI/2)),'cobre' if i!=2 else 'hierro','cobre' if i!=2 else 'negro')
    for a in(.18,.44):P(tubo([(x+a,yb,z),(x+a,yb-.12,z)],.005,6,(0,0,1)),'cabo','cabo2');P(torno(suave([(.004,-.42),(.050,-.40),(.085,-.32),(.080,-.20),(.045,-.08),(.022,-.03),(.024,.0),(.006,.01)],3),14,.72).en((x+a,yb-.12,z),rot(0,a*3,.06)),'liso','cuero',.06)
    for k in range(10):P(torno(suave([(.004,-.035),(.030,-.02),(.032,.006),(.012,.026),(.004,.045)],2),9).en((x+.70+.030*math.cos(k*2.2),yb-.10-.045*k,z+.030*math.sin(k*2.2)),rot(.5*math.sin(k*2.2),0,.5*math.cos(k*2.2))),'liso','crema',.08)
    P(tubo([(x+.70,yb,z),(x+.70,yb-.56,z)],.007,6,(0,0,1)),'cabo','cabo2')
    # estribor, contra el costado: los víveres
    for i,(a,b,h) in enumerate(((-1.30,5.02,.74),(-1.88,5.06,.72),(-1.60,5.60,.66))):barril(P,a,YR,b,.27,h,None,False,('roble','claro','roble2')[i],i*1.3)
    P(torno([(.018,-.03),(.018,.05),(.012,.055)],10).en((-1.10,YR+.14,5.22),rot(-PI/2)@rot(0,0,.6)),'bronce','bronce')
    for q in((-1.05,5.60,.80,.3),):saco(P,q[0],YR,q[1],q[2],q[3])
    cesto(P,-1.30,YR+.745,5.02,.20,.18)
    for i in range(8):P(torno([(.031*math.sin(t),.033-.031*math.cos(t)) for t in np.linspace(.05,PI-.05,8)],10).en((-1.30+.09*math.cos(i*2.4)*(i>0),YR+.86+.012*(i%2),5.02+.09*math.sin(i*2.4)*(i>0))),'liso',('rojo','verde','ocre')[i%3],.12)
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
def forro_popa(P):
    """el espejo por dentro: tablas, las cinco ventanas con sus cortinillas y la limera"""
    R0=math.atan2(tz(2.4)-tz(3.4),1.);R=rot(-R0,0,0);k0=math.cos(R0);y0=YC_(0,-15.8)-.03;zi=lambda y:tz(y)+.085;y9=YC_(0,-15.8)+MESETA-.07
    def tabla(x0,x1,a,b,col='roble'):
        if x1-x0>.03:P(caja(((x0+x1)/2,(a+b)/2,zi((a+b)/2)),(x1-x0-.004,(b-a-.004)/k0,.030),R,.007,0),'roble',col,.08)
    w=lambda y:max(tw(y)-.10,.02);ya,yb=VY-VH/2-.02,VY+VH/2+.02
    for a,b in((y0,(y0+ya)/2),((y0+ya)/2,ya)):tabla(-w(a),w(a),a,b,'roble2')
    e=[None]+[q for x in VX for q in(x-VA/2-.02,x+VA/2+.02)]+[None]
    for a,b in zip(np.linspace(ya,yb,6)[:-1],np.linspace(ya,yb,6)[1:]):
        for k in range(0,len(e),2):tabla(-w(a) if e[k] is None else e[k],w(a) if e[k+1] is None else e[k+1],a,b)
    tabla(-w(yb),w(yb),yb,(yb+y9)/2);tabla(-w(yb),w(yb),(yb+y9)/2,y9)
    for sx in VX:
        z=tz(VY)+.055
        for dx in(-.11,.11):P(caja((sx+dx,VY,z),(.022,VH,.026),R,b=.006),'pintada','crema')
        for dy in(-.30,-.10,.10,.30):P(caja((sx,VY+dy,tz(VY+dy)+.055),(VA,.020,.024),b=.006),'pintada','crema')
        for d in(-VA/2-.03,VA/2+.03):P(caja((sx+d,VY,z+.045),(.085,VH+.16,.06),R,b=.014),'roble','oscura')
        for d in(-VH/2-.05,VH/2+.05):P(caja((sx,VY+d,tz(VY+d)+.105),(VA+.16,.075,.075),b=.014),'roble','oscura')
        for s in(1,-1):
            G=[[(sx+s*(VA/2-.11*k*(.35+.65*abs(2*q-1)**1.3)),VY+.48-.92*q,tz(VY+.48-.92*q)+.135+.014*math.sin(k*19)) for k in np.linspace(0,1,15)] for q in np.linspace(0,1,14)];P(lamina(A(G),.006),'lana','rojo',.02)
        P(tubo([(sx-.38,VY+.495,tz(VY+.495)+.14),(sx+.38,VY+.495,tz(VY+.495)+.14)],.010,9),'bronce','bronce')
# faroles: x, z, altura del techo del que cuelgan sobre su piso, cuánto baja el hierro
FARS=dict(farolA=(-.35,-13.25,'q',0),farolB=(2.35,-6.78,'q',0),farolC=(-1.60,13.45,'f',0),farolD=(.92,-6.35,'b',.08),farolE=(-1.62,.30,'b',.08),farolF=(1.72,9.05,'b',.06),farolG=(-1.50,-2.95,'e',0),farolH=(1.10,ZSB+.20,'p',0),farolI=(2.40,-8.55,'b',.05),farolJ=(-2.30,-8.20,'b',.05),farolK=(-2.30,-4.95,'b',.05))
_te=dict(q=lambda x,z:float(yq(x,z))-.195,f=lambda x,z:float(yf(x,z))-.195,b=lambda x,z:YC_(x,z)-.195,e=lambda x,z:YE-.19,p=lambda x,z:YS+1.46)
FAROLES={k:(x,_te[g](x,z)-b,z) for k,(x,z,g,b) in FARS.items()}
def silla(P,x,y,z,ry):
    with P.en((x,y,z),ry=ry):
        for i in range(3):P(caja(((i-1)*.142,.455,0),(.138,.032,.42),b=.007),'roble','roble2',.06)
        P(barre([[u,.482+.018*(1-(u/.2)**2),0] for u in np.linspace(-.18,.18,7)],redondo(.34,.034,.014),(0,0,1)),'lana','rojo',.03)
        for sx in(-.18,.18):
            P(torno(suave([(.018,0),(.024,.02),(.018,.10),(.026,.17),(.020,.30),(.024,.44)],2),12).en((sx,0,.17)),'roble','oscura');P(barre([[sx,0,-.18],[sx,.44,-.18],[sx,.98,-.27]],redondo(.038,.042,.010),(1,0,0)),'roble','oscura')
        for h,q in((.62,-.205),(.78,-.232),(.94,-.262)):P(barre([[u,h+.012*(1-(u/.18)**2),q-.015*(1-(u/.18)**2)] for u in np.linspace(-.18,.18,7)],redondo(.016,.075,.006),(0,1,0)),'roble','roble2',.05)
        for h in(.14,.27):P(tubo([(-.18,h,.17),(.18,h,.17)],.010,7),'roble','oscura');[P(tubo([(s,h+.03,.17),(s,h+.03,-.18)],.010,7),'roble','oscura') for s in(-.18,.18)]
def cartas_enrolladas(P,z0,z1,y):
    """casillero de cartas náuticas en la banda de babor"""
    x=min(mp(z0,y+.05),mp(z1,y+.95),mp(z0,y+.9))-.24;an=math.atan2(mp(z1,y+.9)-mp(z0,y+.9),z1-z0)
    with P.en((x-.05,y,(z0+z1)/2),ry=an):
        for i in range(4):P(caja((0,.06+.30*i,0),(.44,.028,.94),b=.007),'roble','roble2')
        for i in range(4):P(caja((0,.50,-.46+.3067*i),(.44,.94,.028),b=.007),'roble','roble2' if i%3 else 'oscura')
        r=np.random.default_rng(8)
        for i in range(3):
            for j in range(3):
                for k in range(int(r.integers(1,4))):P(torno([(.026,-.24),(.030,-.24),(.030,.24),(.026,.24)],13).en((-.03+r.uniform(-.03,.03),.076+.034+.30*j+(.058 if k==2 else 0),-.3067+.3067*i+(-.05 if k==0 else .05 if k==1 else 0)),rot(0,0,PI/2)),'liso',('papel','crema','lona')[k],.07)
        P(caja((0,.985,0),(.48,.034,.98),b=.010),'roble','oscura')
    return x
def piso_llano(P,zA,zB,y,pi,H,sem=4,baos=()):
    """tablazón llana con los huecos que haga falta: cada tabla se corta donde hay hueco. Debajo, la tapa de brea y los baos"""
    r=np.random.default_rng(sem);w=.205
    def corta(z0,z1,a,b):
        L=[(z0,z1)]
        for h in H:
            if b>h[0]+.02 and a<h[1]-.02:L=[q for s,e in L for q in((s,min(e,h[2])),(max(s,h[3]),e)) if q[1]-q[0]>.06]
        return L
    for c in np.arange(-22,23)*w:
        zs=np.linspace(zA,zB,300);ok=A([pi(z)>abs(c)-w/2-.05 for z in zs])
        if ok.sum()<6:continue
        for z0,z1 in corta(zs[ok][0],zs[ok][-1],c-w/2,c+w/2):
            x=[z0]
            while z1-x[-1]>4.2:x.append(x[-1]+r.uniform(2.,3.6))
            x.append(z1)
            for a,b in zip(x[:-1],x[1:]):
                R=[];h=w/2-.003;hx=[(q[0],q[1]) for q in H if b>q[2]+.02 and a<q[3]-.02]
                for z in np.linspace(a+.003,b-.003,max(2,int((b-a)/.9)+1)):
                    lim=pi(z)+.10;l=np.clip(c-h,-lim,lim-.02);q=np.clip(c+h,-lim+.02,lim)
                    R.append([(l,y-.05,z),(l,y-.006,z),(l+.006,y,z),(q-.006,y,z),(q,y-.006,z),(q,y-.05,z)])
                P(cose(R),'roble','forro',.13)
                for z in(a+.06,b-.06):
                    for d in(-.05,.05):
                        if abs(c+d)<pi(z):P(torno([(.009,-.002),(.009,.001),(.004,.0014)],6).en((c+d,y,z)),'hierro','hierro')
    zs=sorted({zA,zB,*[q for h in H for q in h[2:]]})
    for a,b in zip(zs[:-1],zs[1:]):
        hh=[h for h in H if a>=h[2]-.001 and b<=h[3]+.001];zz=np.linspace(a,b,max(3,int((b-a)/.8)+1))
        for l,q in([(None,hh[0][0]),(hh[0][1],None)] if hh else [(None,None)]):
            f=lambda z:(-(pi(z)+.09) if l is None else l,pi(z)+.09 if q is None else q);P(lamina(A([[(f(z)[0],y-.03,z),(sum(f(z))/2,y-.03,z),(f(z)[1],y-.03,z)] for z in zz]),.01),'brea','brea',0)
    for z in baos:
        g=min(pi(z),mp(z,y-.17))+.08;hh=[h for h in H if h[2]-.06<z<h[3]+.06]
        for a,b in([(-g,hh[0][0]-.08),(hh[0][1]+.08,g)] if hh else [(-g,g)]):
            if b-a>.2:P(caja(((a+b)/2,y-.115,z),(b-a,.115,.15),b=.016),'roble','costilla',.05)
    for h in H:   # esloras y baos que enmarcan cada hueco
        for x in h[:2]:s=1 if x>0 else -1;P(caja((x+s*.035,y-.075,(h[2]+h[3])/2),(.07,.16,h[3]-h[2]+.14),b=.012),'roble','oscura')
        for z,s in((h[2],-1),(h[3],1)):P(caja(((h[0]+h[1])/2,y-.075,z+s*.035),(h[1]-h[0],.16,.07),b=.012),'roble','oscura')
    for sg in(1,-1):   # durmiente: tapa la junta entre las tablas y el forro
        q=[A([sg*max(pi(z)-.115,.06),y+.012,z]) for z in np.linspace(zA+.1,zB-.1,34) if pi(z)>.12];P(barre(A(q),redondo(.19,.016,.005)),'roble','oscura')
PFB=suave([(.040,0),(.045,.02),(.038,.15),(.026,.19),(.024,.26),(.036,.42),(.030,.56),(.022,.68),(.034,.74),(.036,.80)],3)
def baranda_hueco(P,h,y,abre):
    """barandilla alrededor de un hueco; abre: el lado (z) por donde se baja"""
    a,b,c,d=h;a-=.05;b+=.05
    L=[((a,c),(a,d)),((b,c),(b,d))]+([((a,c),(b,c))] if abre!=c else [])+([((a,d),(b,d))] if abre!=d else [])
    for p,q in L:
        p,q=A(p),A(q);l=np.linalg.norm(q-p);n=max(2,int(l/.24));P(barre([[*(p+(q-p)*k),0] for k in(0,.5,1)] and [[(p+(q-p)*k)[0],y+.84,(p+(q-p)*k)[1]] for k in np.linspace(-.03/l,1+.03/l,5)],redondo(.080,.052,.018,2),(0,1,0)),'roble','claro',.03)
        for i in range(n+1):x,z=p+(q-p)*i/n;P(torno(PFB,12).en((x,y,z)),'roble','regala',.04)
def tocon(P,z,r,y0,H,arriba):
    """un palo a su paso por un piso: hasta metro y medio va con el piso; lo de encima, con lo que tenga encima"""
    yt=y0+1.39;P(tubo([[0,y0-.05,z],[0,y0+.6,z],[0,yt-.012,z],[0,yt,z]],[r,r,r,r-.01],26,(0,0,1)),'roble','palo',0,.8)
    for q in(.028,.060,.092,.122,.15,.178,.205):
        if q<r-.02:P(torno([(q-.0035,yt-.0005),(q,yt+.0012),(q+.0035,yt-.0005)],26).en((0,0,z)),'roble','roble2',0)
    P(torno(suave([(r+.13,0),(r+.13,.07),(r+.07,.11),(r+.015,.115)],2),26).en((0,y0,z)),'roble','oscura')
    for y in(.5,1.1):P(torno([(r-.002,-.03),(r+.014,-.028),(r+.014,.028),(r-.002,.03)],28).en((0,y0+y,z)),'hierro','hierro')
    if arriba:
        with P.grupo(arriba):P(tubo([[0,yt+.002,z],[0,yt+.012,z],[0,(yt+y0+H)/2,z],[0,y0+H,z]],[r-.01,r,r,r],26,(0,0,1)),'roble','palo',0,.8)
def santabarbara(P):
    """la santabárbara: a popa de la bodega, bajo el agua y detrás de un mamparo. Se entra de uno en uno; el farol se queda fuera, detrás de un vidrio"""
    z=ZSB;w=mp(z,YE-.3);n=round(2*w/.16);b=2*w/n;t=YE-.17
    for i in range(n):
        x0,x1=-w+b*i,-w+b*(i+1);m=(x0+x1)/2
        tr=[(YS+1.89,t)] if abs(m)<.40 else [(YS,YS+.84),(YS+1.34,t)] if .86<m<1.32 else [(YS,t)]
        for lo,hi in tr:tablon(P,x0+.002,x1-.002,z,lo,hi,YS)
    for x in(-.42,.42):P(caja((x,YS+.95,z),(.095,1.90,.12),b=.014),'roble','oscura')
    P(caja((0,YS+1.885,z),(.94,.09,.13),b=.014),'roble','oscura')
    for y in(.42,1.45):
        for s in(1,-1):
            k=mp(z,YS+y)-.06
            if k>.60:P(caja((s*(k+.47)/2,YS+y,z+.037),(k-.47,.09,.028),b=.008),'roble','roble2',.04)
    cx,cy=1.09,YS+1.09;P(caja((cx,cy,z),(.46,.46,.012)),'vidrio','negro',0);P.p[-1]=('vidrios',*P.p[-1][1:6],.25)
    for d in(-.245,.245):P(caja((cx+d,cy,z),(.05,.54,.085),b=.010),'roble','oscura');P(caja((cx,cy+d,z),(.54,.05,.085),b=.010),'roble','oscura')
    P(caja((cx,cy-.27,z+.17),(.36,.035,.30),b=.010),'roble','oscura')
    hoja_puerta(P,(-.38,YS,z-.03),PI/2+.30,.70,1.70,1)
    zz=np.linspace(-9.5,z-.05,8);k=lambda q:mp(q,YS)-.03;P(cose([[(-k(q),YS+.002,q),(k(q),YS+.002,q),(k(q),YS+.008,q),(-k(q),YS+.008,q)] for q in zz]),'hierro','plomo',.03)
    r=np.random.default_rng(31)
    for s in(1,-1):   # estantes con los cartuchos de lanilla ya hechos
        for h in(.62,1.02,1.42):
            y=YS+h;zz=np.linspace(-9.35,z-.10,7);p=A([[s*(mp(q,y)-.17),y,q] for q in zz]);P(barre(p,redondo(.30,.030,.008),(0,1,0)),'roble','roble2');P(barre(p+A([-s*.145,.045,0]),redondo(.018,.075,.006),(0,1,0)),'roble','oscura')
            for q in zz[::3]:x=s*(mp(q,y)-.17);P(caja((x,y-.05,q),(.28,.07,.05),b=.010),'roble','oscura')
            for q in np.arange(-9.27,z-.17,.122):
                for d in(.085,.225):x=s*(mp(q,y)-.02-d);hh=r.uniform(.20,.225);P(torno(suave([(.001,0),(.044,.004),(.048,.04),(.048,hh-.035),(.030,hh-.012),(.016,hh),(.026,hh+.020),(.018,hh+.026),(.001,hh+.022)],1),9).en((x+r.uniform(-.005,.005),y+.015,q)),'lana',('crema','lona','lona2')[int(r.integers(3))],.06)
    for x,q,y in((-.34,-9.30,0),(.02,-9.34,0),(.38,-9.30,0),(-.17,-9.32,.44),(.20,-9.32,.44),(-.52,-8.92,0),(.56,-8.90,0)):barrilillo(P,x,YS+.008+y,q,x*7)
def agua(P):
    """la aguada: pipas acostadas de banda a banda en dos camas, y su mamparo"""
    z=6.20
    for x in(-1.08,-.36,.36,1.08):tumbado(P,x,YS+.36,z,.335,.90,x*3,('roble','roble2')[int(x*9)%2])
    for x in(-.72,0,.72,1.44,-1.44):tumbado(P,x,YS+.36+.585,z+.02,.335,.90,x*2,('roble2','roble')[int(x*9)%2])
    for q in(-.3,.3):P(caja((0,YS+.02,z+q),(2.9,.04,.09),b=.008),'roble','oscura')
    P(torno([(.018,-.03),(.018,.05),(.012,.055)],10).en((.36,YS+.14,z-.46),rot(-PI/2)),'bronce','bronce');cubo(P,.36,YS,5.40,k=.9)
    pared(P,(-mp(6.85,YE-.4),6.85),(mp(6.85,YE-.4),6.85),lambda x,z:fondo_(x,z,YS),YE-.17,Y=YS,tr=(YS+.5,YS+1.4))
def despensa(P):
    """a los lados de la escala de la bodega: la carne salada, la galleta y el vino de la cámara"""
    for i,(x,z,h) in enumerate(((-1.40,-6.85,.80),(-1.62,-6.22,.80),(-1.78,-5.58,.80),(-1.92,-4.94,.76),(1.40,-6.85,.78),(1.62,-6.22,.80))):barril(P,x,YS+.01,z,.285,h,None,False,('roble','roble2','claro')[i%3],i*1.3)
    for i,(x,z,s,a) in enumerate(((1.60,-5.55,1.05,.3),(1.86,-5.10,1.0,1.7),(1.52,-5.02,.95,2.6))):saco(P,x,YS,z,s,a)
    saco(P,1.66,YS+.42,-5.25,.92,.9,.2)
def mesa_rancho(P,s,z,i):
    """una mesa por rancho de cuatro, colgada de los baos para que no baile, con sus dos bancos, y cada una puesta de una manera"""
    x0,x1=1.62,3.02;y=YE+.74;xm=s*(x0+x1)/2
    for k in range(3):P(caja((xm,y-.02,z+(k-1)*.215),(x1-x0,.040,.212),b=.009),'roble','claro',.07)
    for q in(x0+.16,x1-.16):P(caja((s*q,y-.07,z),(.07,.06,.58),b=.010),'roble','roble2')
    for q in(-.30,.30):P(caja((xm,y+.012,z+q*1.10),(x1-x0,.05,.022),b=.006),'roble','oscura')
    for q in(-.24,.24):   # los dos cabos de los que cuelga por la punta de crujía
        with P.grupo('cubierta'):P(tubo([(s*(x0+.10),y+.64,z+q),(s*(x0+.10),YC_(x0,z)-.18,z+q*.55)],.011,7,(1,0,0)),'cabo','cabo',soga=.011)
        P(tubo([(s*(x0+.10),y-.05,z+q*1.0),(s*(x0+.10),y+.30,z+q),(s*(x0+.10),y+.64,z+q)],.011,7,(1,0,0)),'cabo','cabo',soga=.011)
    P(caja((s*(x1-.10),YE+.36,z),(.07,.70,.42),b=.012),'roble','roble2')
    for q in(-.62,.62):
        P(caja((xm,YE+.43,z+q),(x1-x0-.1,.045,.26),b=.012),'roble','claro',.06)
        for k in(x0+.18,x1-.22):P(caja((s*k,YE+.21,z+q),(.05,.41,.22),b=.012),'roble','roble2')
    r=np.random.default_rng(50+i);g=lambda:(xm+r.uniform(-.55,.55),z+r.uniform(-.18,.18))
    for k,(a,b) in enumerate(((-.42,.17),(-.42,-.17),(.30,.17),(.30,-.17))[:2+i%3]):   # plato y jarra de cada uno
        P(torno(suave([(.001,0),(.10,.004),(.125,.020),(.121,.024),(.09,.010),(.001,.008)],2),20).en((xm+a,y,z+b)),'liso' if i%2 else 'roble','loza' if i%2 else 'roble2',.05);P(torno(suave([(.001,0),(.040,.002),(.043,.02),(.036,.09),(.039,.105),(.034,.105),(.033,.02),(.001,.015)],2),14).en((xm+a+.17,y,z+b*.8)),'bronce','plomo')
        if k%2==i%2:P(torno(suave([(.001,.008),(.075,.012),(.060,.030),(.001,.040)],2),14).en((xm+a,y,z+b)),'liso',('cuero','ocre','teja')[(i+k)%3],.08)
    if i%2==0:P(torno(suave([(.001,0),(.13,.006),(.165,.08),(.170,.17),(.158,.17),(.150,.08),(.11,.02),(.001,.016)],2),24).en((xm-.03,y,z)),'cobre','cobre');P(torno([(.150,.12),(.150,.122),(.001,.124)],20).en((xm-.03,y,z)),'liso','cuero',0)
    else:
        for k in range(3):P(torno(suave([(.001,-.002),(.070,.004),(.085,.030),(.06,.062),(.001,.072)],2),16,.72).en((xm-.05+.14*(k%2),y+.050*(k==2),z-.06+.08*k),rot(0,k*1.1,0)),'liso','ocre',.05)
    P(torno([(.040,0),(.042,.005),(.012,.012),(.014,.05),(.010,.052)],14).en((xm+.52,y,z)),'bronce','bronce');P(torno([(.011,.04),(.011,.12),(.006,.124)],10).en((xm+.52,y,z)),'liso','cera')
def cirujano(P):
    """el sitio del cirujano: mesa de operar con sus correas, el estuche abierto, el botiquín de cajones, la palangana, los cubos con arena y la percha"""
    x0,z0,z1=CIR;t=lambda x,z:YC_(x,z)-.12
    pared(P,(x0,z0),(x0,z1),YE,t,(.95,1.85),alto=1.86,Y=YE,tr=(YE+.45,YE+1.55));k=mp(z0,.9);pared(P,(x0,z0),(k,z0),lambda x,z:fondo_(x,z,YE),t,Y=YE,tr=(YE+.45,YE+1.55));k=mp(z1,.9);pared(P,(x0,z1),(k,z1),lambda x,z:fondo_(x,z,YE),t,Y=YE,tr=(YE+.45,YE+1.55))
    x,z=1.86,10.05;y=YE+.80;L=1.86   # la mesa
    for q in(-1,0,1):P(caja((x+q*.215,y-.03,z),(.210,.06,L),b=.012),'roble','claro',.05)
    for q in(-1,1):
        for u in(-.74,.74):P(caja((x+q*.25,YE+.37,z+u),(.09,.74,.09),b=.014),'roble','roble2')
        P(caja((x+q*.25,y-.12,z),(.05,.11,L-.3),b=.010),'roble','roble2')
    for u in(-.74,.74):P(caja((x,YE+.20,z+u),(.44,.08,.06),b=.010),'roble','roble2')
    G=[[(x+.315*(2*u-1)*(1 if .04<u<.96 else 1.02),y+.012-(.11*max(0,abs(2*u-1)-.95)/.05)+.004*math.sin(v*31+u*9),z-.88+1.46*v) for u in np.linspace(0,1,21)] for v in np.linspace(0,1,24)];P(lamina(A(G),.008),'lona','blanco',.02)
    P(caja((x,y+.055,z+.66),(.40,.10,.26),b=.040,n=3),'lona','lona2',.02)
    for u in(-.42,.08):   # correas
        P(barre([[x-.335,y-.10,z+u],[x-.335,y+.01,z+u],[x-.30,y+.028,z+u],[x,y+.030,z+u],[x+.30,y+.028,z+u],[x+.335,y+.01,z+u],[x+.335,y-.10,z+u]],redondo(.050,.007,.002),(0,0,1)),'liso','cuero',.04);P(caja((x+.10,y+.036,z+u),(.06,.008,.066),b=.003),'bronce','bronce')
    # aparador del botiquín, contra el tabique de popa: cajoncitos arriba, frascos y la palangana
    xb,zb=2.18,z0+.235;w=1.10;P(caja((xb,YE+.42,zb),(w,.84,.38),b=.012),'roble','roble2',.03);P(caja((xb,YE+.86,zb),(w+.05,.045,.43),b=.014),'roble','oscura')
    for i in range(4):
        for j in range(3):
            a=xb-w/2+.14+(w-.28)/3*i;b=YE+.20+.23*j;P(caja((a,b,zb+.195),(.225,.195,.022),b=.007),'roble','roble',.05);P(torno([(.009,0),(.014,.010),(.001,.017)],10).en((a,b,zb+.207),rot(PI/2)),'bronce','bronce')
    r=np.random.default_rng(9)
    for h in(1.18,1.46):
        P(caja((xb,YE+h,zb-.10),(w,.026,.17),b=.006),'roble','roble2');P(caja((xb,YE+h+.045,zb-.02),(w,.014,.012),b=.003),'roble','oscura')
        for i in range(9):
            a=xb-w/2+.075+.119*i;hh=r.uniform(.11,.17);q=r.uniform(.030,.042);P(torno(suave([(.001,0),(q,.003),(q,hh*.62),(q*.38,hh*.80),(q*.36,hh*.95),(q*.5,hh),(.001,hh)],2),13).en((a,YE+h+.013,zb-.10)),'liso',('verde','loza','teja','azul','loza','ocre')[int(r.integers(6))],.06);P(torno([(q*.3,hh-.005),(q*.3,hh+.018),(.001,hh+.020)],9).en((a,YE+h+.013,zb-.10)),'roble','claro')
    for s in(-1,1):P(caja((xb+s*(w/2+.012),YE+1.28,zb-.10),(.028,.80,.20),b=.008),'roble','oscura')
    P(torno(suave([(.001,0),(.08,.003),(.165,.055),(.185,.075),(.180,.082),(.155,.062),(.07,.014),(.001,.012)],2),26).en((xb-.30,YE+.885,zb+.01)),'cobre','cobre');P(torno([(.140,.050),(.140,.051),(.001,.052)],22).en((xb-.30,YE+.885,zb+.01)),'vidrio','azul',0);P.p[-1]=('vidrios',*P.p[-1][1:6],.25)
    # el estuche: caja forrada de paño con la sierra, los cuchillos y las tenazas en su hueco
    with P.en((xb+.22,YE+.883,zb+.02),ry=.12):
        P(caja((0,.022,0),(.50,.044,.27),b=.006),'roble','oscura');P(caja((0,.0455,0),(.47,.005,.24),b=.001),'lana','rojo',.02);P(caja((0,.15,-.150),(.50,.27,.030),rot(-.22,0,0),.006),'roble','oscura');P(caja((0,.152,-.131),(.46,.23,.004),rot(-.22,0,0),.001),'lana','rojo',.02)
        for i,l in enumerate((.20,.17,.14)):P(caja((-.10,.0505,-.085+.040*i),(l,.004,.016),rot(0,0,0),.001),'hierro','hierro2');P(tubo([(-.10-l/2,.053,-.085+.040*i),(-.10-l/2-.075,.053,-.085+.040*i)],[.007,.009],8),'roble','negro')
        P(caja((.0,.0505,.055),(.24,.003,.045),b=.001),'hierro','plomo');P(barre(curva([(-.12,.055,.05),(-.17,.055,.03),(-.21,.055,.055),(-.17,.055,.085),(-.12,.055,.07)],12),redondo(.014,.016,.004),(0,1,0)),'roble','negro')
        for s in(1,-1):P(tubo(curva([(.10,.055,-.05+s*.006),(.15,.055,-.05-s*.010),(.21,.055,-.05-s*.032)],8),[.003,.004,.004,.004,.004,.004,.004,.005],7),'hierro','hierro2')
    for i in range(4):P(torno([(.020,-.05),(.030,-.05),(.030,.05),(.020,.05)],14).en((xb+.44,YE+.913+.052*(i==3),zb+.05-.062*(i%3)),rot(0,0,PI/2)),'lona','blanco',.03)
    # el cubo de la arena y el de los vendajes, taburete, y el mandil colgado
    cubo(P,1.28,YE,z1-.36,k=1.0);cubo(P,2.38,YE,z1-.62,k=.9);P(torno([(.125,.20),(.06,.235),(.001,.245)],16).en((1.28,YE,z1-.36)),'liso','ocre',.05)
    with P.en((2.52,YE,z0+1.02),ry=.4):
        P(torno(suave([(.001,.42),(.15,.425),(.17,.44),(.17,.46),(.155,.47),(.001,.465)],2),22),'roble','roble')
        for q in range(3):a=q*2*PI/3;P(tubo([(.09*math.cos(a),.43,.09*math.sin(a)),(.145*math.cos(a),0,.145*math.sin(a))],[.018,.014],9),'roble','oscura')
    zc=z1-.045;P(caja((1.75,YE+1.52,zc),(.62,.07,.022),b=.007),'roble','oscura')
    for q in(1.55,1.75,1.95):P(tubo(curva([(q,YE+1.52,zc-.01),(q,YE+1.53,zc-.07),(q,YE+1.57,zc-.085)],7),.011,9),'roble','claro')
    G=[[(1.62+(.09+.17*min(1,q*2.5)**.6)*k,YE+1.52-.84*q-.02*abs(k)*(q<.1),zc-.055-.05*(1-k*k)*(.5+.5*min(q*4,1))-.010*math.sin(k*11+q*2)*q*1.8) for k in np.linspace(-1,1,17)] for q in np.linspace(0,1,16)];P(lamina(A(G),.008),'liso','cuero',.03)
def carpinteria_arriba():pass
def banco_camara(P,x0,x1,zb,y):
    """el banco de la cámara, bajo las ventanas de popa, con sus cajones y los cojines"""
    P(caja(((x0+x1)/2,y+.42,zb),(x1-x0,.045,.62),b=.014),'roble','roble2',.04);m=3;l=(x1-x0-.04)/m
    for i in range(m):x=x0+.02+l*(i+.5);P(caja((x,y+.205,zb+.275),(l-.012,.39,.030),b=.008),'roble','roble',.05);P(caja((x,y+.205,zb+.294),(l-.13,.26,.020),b=.010),'roble','roble2',.04);P(torno([(.010,0),(.016,.012),(.001,.02)],12).en((x,y+.30,zb+.304),rot(PI/2)),'bronce','bronce')
    cj=cojines(P);xm=(x0+x1)/2;cj(x0+.03,xm-.02,y+.443,zb,.54,.115,'rojo');cj(xm+.02,x1-.03,y+.443,zb,.54,.115,'rojo')
    for x,c,r_ in((x0+.32,'verde',.35),(x1-.32,'azul',-.4)):
        with P.en((x,y+.74,zb-.02),rot(-.40,r_,0)):cj(-.17,.17,0,0,.32,.12,c,2,2)
YCM=float(yc(1.3,-13.2))     # el suelo de la cámara, donde se apoyan los muebles
XCA=-.10;YFO=float(yc(.3,ZCO))-.01;YCO=float(yc(1.4,13.2))-.012
def interior(P):
    with P.grupo('camara'):   # ---- la batería: la cámara a popa y el fogón a proa
        forro_popa(P);w=min(mp(MAM,YCM+.5),mp(MAM,YCM+1.6));Y=float(yc(2.9,MAM))-.01
        pared(P,(-w,MAM),(w,MAM),lambda x,z:YC_(x,z)-.01,lambda x,z:float(yq(x,z))-.09,(.55+w,1.25+w),alto=1.90,Y=Y,tr=(Y+.45,Y+1.45));hoja_puerta(P,(1.23,Y+.03,MAM-.05),-PI/2-.25+PI,.66,1.80,1)
        d=YCM-MU.YCAM
        with marco_en(P,d,-4.62),P.en((XCA,0,0)):camara_centro(P)
        banco_camara(P,-.92,mp(-15.6,YCM+.3)-.03,-15.52,YC_(1.2,-15.5))
        with marco_en(P,d,-6.05):cama(P)
        with marco_en(P,d,-4.86):aparador(P)
        cartas_enrolladas(P,-14.86,-13.86,YCM-.02);silla(P,XCA-.02,YCM,-13.95,.12);silla(P,-1.35,YCM,-12.55,PI/2+.3)
        with marco_en(P,YCM+.0-MU.YS,ZCO-FOG[1]),P.en((.32-FOG[0],0,0)):
            a=MU.CHI;MU.CHI=(FOG[0]+CHI[0]-.32,FOG[1]+CHI[1]-ZCO);b=MU.YS;MU.YS=YFO-(YCM-b);MU.TUBO=MEC;fogon(P);MU.CHI=a;MU.YS=b
        with marco_en(P,0,8.35):cocina(P,YCO)
        for z,r in((ZT,.225),(ZZ,.172)):tocon(P,z,r,YC_(0,z),MESETA if z<0 else MEC,'alcazar')
        # chilleras: las balas de cada pieza, en la amurada bajo techo
        for z in(-9.2,-6.78,10.9):
            for s in(1,-1):
                x=lambda q:s*(media_d(q,.25)-.235);P(barre([[x(q),float(yd(q))+.16,q] for q in(z-.36,z,z+.36)],redondo(.15,.07,.012),(0,1,0)),'roble','oscura')
                for q in np.arange(z-.29,z+.30,.116):bala(P,x(q),float(yd(q))+.225,q)
    with P.grupo('entre'):   # ---- el entrepuente
        piso_llano(P,-12.9,14.3,YE,pisoe,[ESB,BOD],7,[z for z in np.arange(-12.4,14.,.95)])
        baranda_hueco(P,ESB,YE,ESB[2]);baranda_hueco(P,BOD,YE,None)
        escala(P,ESC_[2],YC_(0,ESC_[2]),ESC_[3]-.05,YE,11);escala(P,POP[3]-.02,YC_(0,POP[3]),POP[2]+.03,YE,11,.86)
        t=lambda x,z:YC_(x,z)-.12
        for s,pu in((1,(2.80,3.72)),(-1,(2.80,3.72))):   # camarotes de popa: tabique a lo largo con su puerta, y los dos cierres
            pared(P,(s*XT,ZE[0]),(s*XT,ZE[1]),YE,t,pu,alto=1.86,Y=YE,tr=(YE+.45,YE+1.55))
            for z in ZE:a,b=s*XT,s*mp(z,1.);pared(P,(min(a,b),z),(max(a,b),z),lambda x,z:fondo_(x,z,YE),t,Y=YE,tr=(YE+.45,YE+1.55))
            hoja_puerta(P,(s*(XT+.03),YE,ZE[0]+3.70),PI/2-s*(PI/2-.25)+(0 if s>0 else 0),.70,1.80,1)
        with marco_en(P,YE-MU.YCAM,-2.55),P.en((-.20,0,0)):armero(P)
        with marco_en(P,YE-MU.YCAM,-1.05):cama(P)
        for z,c,k in((-10.75,'roble2',1),(-8.05,'oscura',1)):x=k*(mp(z,YE+.3)-.62);cofre(P,x,YE,z,(.50,.40,.80),.15*k,c,.12,'hierro')
        cofre(P,-1.72,YE,-10.95,(.46,.36,.60),0,'roble',.10,'hierro')
        with suelo_en(YE):
            with P.en((2.35,YE+1.02,ZE[1]-.03+0)):
                with P.en((.75,-1.02-.0,3.292)):percha(P)
        with marco_en(P,YE-MU.YS,TAB_[0]):banco(P);tablas_de_obra(P)
        for i,(s,z) in enumerate(MESAS):mesa_rancho(P,s,z,i)
        for i,(s,z) in enumerate(((1,-2.45),(-1,-2.45),(1,.30),(-1,.30),(1,2.65),(-1,2.65))):q=mp(z-.25,YE+.3)-mp(z+.25,YE+.3);cofre(P,s*(min(mp(z,YE+.05),mp(z,YE+.35))-.27),YE,z,(.40,.32,.50),-s*math.atan2(q,.5),('roble2','roble','forro','oscura')[i%4],.07)
        for i,(s,x,y) in enumerate(((1,2.30,.86),(1,3.12,.80),(-1,2.30,.80),(-1,3.12,.88))):coy(P,s,5.22,7.55,y,x)
        for i,z in enumerate((-3.6,-3.1,-2.0,-.2,.9,2.1,3.2,4.4)):   # coyes liados, colgados del costado
            for s in(1,-1):x=s*(mp(z,YE+1.35)-.10);P(torno([(.012,-.09),(.015,0),(.011,.012)],9).en((x,YE+1.52,z),rot(0,0,s*(PI/2-.3))),'roble','claro');madeja(P,x-s*.05,YE+1.50,z,.085+.01*(i%2),.42+.05*(i%3),5,g=.013)
        a=MU.ARC,MU.coy;MU.ARC=[(-1,5.72),(-1,6.28)];MU.coy=lambda *q:None
        with marco_en(P,YE-MU.YS,4.25):rancho(P)
        MU.ARC,MU.coy=a;cirujano(P)
        z=MVE;w=mp(z,.9);pared(P,(-w,z),(w,z),lambda x,z:fondo_(x,z,YE),t,(w-1.34,w-.58),alto=1.92,Y=YE,tr=(YE+.45,YE+1.55))
        with marco_en(P,YE-MU.YS,4.97):velas(P)
        for z,r in((ZM,.24),(ZT,.225),(ZZ,.172)):tocon(P,z,r,YE,YC_(0,z)-YE,'cubierta')
        for x,z in((1.42,.62),(-1.42,.62),(1.42,4.25),(-1.42,4.25),(.95,-3.55),(-.95,-3.55)):   # puntales bajo la batería
            P(torno([(q,h) for q,h in((.075,0),(.075,.06),(.055,.10),(.050,.20),(.062,.7),(.055,1.39))],16).en((x,YE,z)),'roble','roble2',.03)
            with P.grupo('cubierta'):P(torno([(q,h) for q,h in((.055,1.391),(.048,1.75),(.070,1.84),(.075,YC_(x,z)-YE-.17))],16).en((x,YE,z)),'roble','roble2',.03)
    with P.grupo('interior'):   # ---- la bodega
        solado(P,-9.7,7.0,YS,piso)
        for sg in(1,-1):q=[A([sg*max(piso(z)-.115,.06),YS+.012,z]) for z in np.linspace(-9.6,6.8,30)];P(barre(A(q),redondo(.19,.016,.005)),'roble','oscura')
        escala(P,ESB[2]+.02,YE,ESB[3]-.03,YS,11,.86);santabarbara(P);agua(P);despensa(P)
        with marco_en(P,0,DZB):bodega(P)
        with P.en((BOMBA_[0]-MU.BOMBA_[0],YS-MU.YS,BOMBA_[1]-MU.BOMBA_[1])):bomba(P)
    with P.grupo('mecha'):   # el palo mayor en la bodega. Aparte: se quita de en medio al darle a la bomba
        tocon(P,ZM,.24,YS,YE-YS,'entre');P(torno(suave([(.42,0),(.42,.10),(.35,.14),(.26,.145)],2),26).en((0,YS,ZM)),'roble','oscura')
    for g,o in FAROLES.items():
        with P.grupo(g):y0=o[1];P(tubo(curva([(o[0],y0+.012,o[2]),(o[0]+.016,y0-.004,o[2]),(o[0],y0-.020,o[2])],7),.005,6),'hierro','hierro');P(tubo([(o[0],y0-.012,o[2]),(o[0],y0-.12,o[2])],.0045,6,(0,0,1)),'hierro','hierro');farol(P,o[0],y0-.12-.42,o[2],1.,True)
    for g,o in FAROLES.items():
        k,b=FARS[g][2:]
        if k=='p':continue
        with P.grupo(dict(q='alcazar',f='alcazar',b='cubierta',e='entre')[k]):P(torno([(.020,0),(.024,.006),(.010,.014)],10).en((o[0],o[1]+.008+b,o[2]),rot(PI)),'hierro','hierro');b and P(tubo([(o[0],o[1]+.004,o[2]),(o[0],o[1]+b+.004,o[2])],.0045,6,(0,0,1)),'hierro','hierro')
