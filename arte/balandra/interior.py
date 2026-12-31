"""Bajo cubierta: taller, pañol de pólvora, bodega, rancho, pañol de velas y la cámara, un metro más alta. Las cajas de choque están en choques.py."""
from cubierta import *
PZ=(-1.62,-.86,-6.55)                 # los peldaños de la bodega a la cámara: x0, x1 y hasta dónde suben (empiezan en el mamparo, z=ZA)
MR=3.95;MV=7.50                         # mamparos del rancho y del pañol de velas
mp=lambda z,y:media(z,y)-.205           # cara de dentro del forro
def escala(P,zA,yA,zB,yB,N,w=.92,x=0.,hu=.25):
    """de arriba (zA,yA) a abajo (zB,yB), con N alturas"""
    s=1 if zB>zA else -1;L=abs(zB-zA)
    for i in range(1,N):
        k=(i-.5)/(N-1);y=yA-(yA-yB)*i/N;z=zA+s*(.10+(L-.14)*k);P(caja((x,y-.02,z),(w,.045,hu),b=.012,n=2),'roble','claro',.06)
        for q in(1,-1):clavo(P,(x+q*(w/2+.053),y-.02,z),(q,0,0),.012,.006)
    a=A([x,yA-.10,zA+s*.02]);b=A([x,yB+.03,zB])
    for q in(1,-1):P(barre([a+[q*(w/2+.024),0,0],(a+b)/2+[q*(w/2+.024),0,0],b+[q*(w/2+.024),0,0]],redondo(.056,.27 if hu>.2 else .16,.012),(1,0,0)),'roble','roble2',.03)
def solado(P,zA,zB,y,pi,hueco=None,sem=4):
    r=np.random.default_rng(sem);w=.205
    for c in np.arange(-17,18)*w:
        zs=np.linspace(zA,zB,300);ok=A([pi(z)>abs(c)+.02 for z in zs])
        if ok.sum()<15:continue
        z0,z1=zs[ok][0],zs[ok][-1]
        tr=[(z0,z1)]
        if hueco and c+w/2>hueco[0]+.02 and c-w/2<hueco[1]-.02:tr=[(z0,hueco[2])]
        for z0,z1 in tr:
            x=[z0]
            while z1-x[-1]>4.2:x.append(x[-1]+r.uniform(2.,3.6))
            x.append(z1)
            for a,b in zip(x[:-1],x[1:]):
                R=[];h=w/2-.003
                for z in np.linspace(a+.003,b-.003,max(2,int((b-a)/.9)+1)):lim=pi(z)+.10;l=np.clip(c-h,-lim,lim-.02);q=np.clip(c+h,-lim+.02,lim);R.append([(l,y-.05,z),(l,y-.006,z),(l+.006,y,z),(q-.006,y,z),(q,y-.006,z),(q,y-.05,z)])
                P(cose(R),'roble','forro',.13)
                for z in(a+.06,b-.06):
                    for d in(-.05,.05):
                        if abs(c+d)<pi(z):P(torno([(.009,-.002),(.009,.001),(.004,.0014)],6).en((c+d,y,z)),'hierro','hierro')
    zz=np.linspace(zA,(hueco[2]-.01) if hueco else zB,30);P(lamina(A([[(-(pi(z)+.09),y-.03,z),(0,y-.03,z),(pi(z)+.09,y-.03,z)] for z in zz]),.01),'brea','brea',0)
    if hueco:
        for a,b in((None,hueco[0]),(hueco[1],None)):
            zz=np.linspace(hueco[2]-.01,zB,8);P(lamina(A([[((-(pi(z)+.09)) if a is None else a,y-.03,z),(b if b is not None else pi(z)+.09,y-.03,z)] for z in zz]),.01),'brea','brea',0)
def pared(P,a,b,y0,y1,puerta=None,col='roble',an=.165,tr=(-.30,1.0),alto=1.95):
    """tabique de tablas de pie entre dos puntos (x,z). y0, y1: funciones de (x,z) o números. puerta: (desde, hasta) en metros por el tabique"""
    a=A(a,float);b=A(b,float);L=np.linalg.norm(b-a);d=(b-a)/L;ry=math.atan2(-d[1],d[0]);n=max(1,round(L/an));w=L/n;f=lambda q,x,z:q(x,z) if callable(q) else q
    for i in range(n):
        u=(i+.5)*w;x,z=a+d*u;lo,hi=f(y0,x,z),f(y1,x,z)
        if puerta and puerta[0]-.03<u<puerta[1]+.03:lo=YS+alto+.05
        if hi-lo>.05:P(caja((x,(lo+hi)/2,z),(w-.004,hi-lo,.045),rot(0,ry,0),.009,1),'roble',col,.11)
    for y in tr:
        for p,q in([(0,puerta[0]-.08),(puerta[1]+.08,L)] if puerta else [(0,L)]):
            if q-p>.12:
                x,z=a+d*(p+q)/2
                for s in(1,-1):P(caja(A([x,y,z])+rot(0,ry,0)@A([0,0,s*.036]),(q-p,.10,.030),rot(0,ry,0),.008),'roble','roble2',.04)
    if puerta:
        for u in(puerta[0]-.03,puerta[1]+.03):x,z=a+d*u;P(caja((x,YS+alto/2+.02,z),(.095,alto+.04,.12),rot(0,ry,0),.014),'roble','oscura')
        x,z=a+d*sum(puerta)/2;P(caja((x,YS+alto+.02,z),(puerta[1]-puerta[0]+.17,.10,.13),rot(0,ry,0),.014),'roble','oscura')
def hoja_puerta(P,o,ry,w=.72,h=1.85,sg=1):
    """hoja de puerta con su gozne en o"""
    with P.en(o,rot(0,ry,0)):
        n=round(w/.15)
        for i in range(n):P(caja((sg*w/n*(i+.5),h/2+.02,0),(w/n-.004,h,.036),b=.008,eje=1),'roble','roble2',.10)
        for y in(.35,1.45):P(caja((sg*w/2,y,.032),(w-.04,.11,.028),b=.008),'roble','oscura');P(caja((sg*w*.42,y,.050),(w*.8,.045,.008),b=.003),'hierro','hierro')
        P(aro(.036,.007,18,7).en((sg*(w-.08),.95,.055),rot(PI/2)),'hierro','hierro')
def largo(x,z):return float(yc(x,z))-.045
def fondo_(x,z):
    """hasta dónde baja una tabla de pie junto al costado"""
    y=YS
    while mp(z,y)<abs(x)+.03 and y<1.3:y+=.03
    return y
def cofre(P,x,y,z,t,ry=0.,col='roble2',arco=.10,cinchos='hierro'):
    a,h,b=t
    with P.en((x,y,z),ry=ry):
        n=max(2,int(h/.15))
        for i in range(n):
            hh=h/n;yy=hh*(i+.5)
            for s in(1,-1):P(caja((0,yy,s*(b/2-.012)),(a,hh-.003,.024),b=.005),'roble',col,.10);P(caja((s*(a/2-.012),yy,0),(.024,hh-.003,b-.05),b=.005),'roble',col,.10)
        P(caja((0,.02,0),(a-.03,.03,b-.03)),'roble',col)
        if arco:
            t_=np.linspace(0,PI,11)
            for i in range(10):
                q=(t_[i]+t_[i+1])/2;l=PI*b/2/10*(1.0);e=arco/(b/2);c=A([0,h+.012+math.sin(q)*arco,-math.cos(q)*(b/2-.004)]);d=nz(A([0,math.cos(q)*arco,math.sin(q)*b/2]));L=math.hypot(math.cos(q)*arco,math.sin(q)*b/2)*PI/10;R=np.stack([[1.,0,0],np.cross(d,[1.,0,0]),d],1);P(caja(c,(a+.02,.022,L+.002),R,.004),'roble',col,.10)
            for s in(1,-1):P(cose([[(s*(a/2-.012)+d,h+math.sin(q)*(arco-.008),-math.cos(q)*(b/2-.014)) for q in t_] for d in(-.010,.010)]),'roble',col)
        else:
            for k in range(3):P(caja((0,h+.013,(k-1)*b/3),(a+.02,.026,b/3-.003),b=.006),'roble',col,.10)
        for u in(-.32,.32):
            pts=[(u*a,.03,-b/2-.004),(u*a,h,-b/2-.004)]+([(u*a,h+.026+math.sin(q)*arco,-math.cos(q)*(b/2+.004)) for q in np.linspace(.12,PI-.12,11)] if arco else [(u*a,h+.030,-b/2+.01),(u*a,h+.030,b/2-.01)])+[(u*a,h,b/2+.004),(u*a,.03,b/2+.004)]
            P(barre(pts,redondo(.045,.006,.002),(1,0,0)),cinchos,cinchos)
        for s in(1,-1):P(tubo(curva([(s*(a/2+.012),h*.62,-.07),(s*(a/2+.030),h*.52,-.05),(s*(a/2+.034),h*.50,0),(s*(a/2+.030),h*.52,.05),(s*(a/2+.012),h*.62,.07)],12),.008,8,(1,0,0)),cinchos,cinchos)
        P(caja((0,h-.03,b/2+.006),(.075,.10,.012),b=.005),cinchos,cinchos)
def cajon(P,x,y,z,t,ry=0.,col='forro',marca=None):
    a,h,b=t
    with P.en((x,y,z),ry=ry):
        n=max(3,round(h/.14));hh=h/n
        for i in range(n):
            for s in(1,-1):P(caja((0,hh*(i+.5),s*(b/2-.011)),(a,hh-.005,.022),b=.004),'roble',col,.12);P(caja((s*(a/2-.011),hh*(i+.5),0),(.022,hh-.005,b-.046),b=.004),'roble',col,.12)
        m=max(3,round(b/.14))
        for k in range(m):P(caja((0,h-.010,-b/2+(k+.5)*b/m),(a,.020,b/m-.005),b=.004),'roble',col,.12)
        P(caja((0,h*.5,0),(a-.05,h-.05,b-.05)),'brea','brea',0)
        for sx in(1,-1):
            for sz in(1,-1):
                P(caja((sx*(a/2-.035),h/2,sz*(b/2+.010)),(.070,h,.020),b=.005),'roble','roble2',.06)
                for yy in(.07,h-.07):clavo(P,(sx*(a/2-.035),yy,sz*(b/2+.020)),(0,0,sz),.009,.004)
        for s in(1,-1):
            q=math.atan2(h-.06,a-.16);P(caja((0,h/2,s*(b/2+.009)),(math.hypot(h-.10,a-.18),.065,.018),rot(0,0,q*s),.005),'roble','roble2',.06)
def saco(P,x,y,z,s,ry,tumbado=0.):
    n=22;pf=suave([(.02,.0),(.15,.004),(.215,.03),(.245,.10),(.250,.19),(.225,.30),(.155,.385),(.062,.425),(.046,.44),(.075,.475),(.090,.505),(.060,.508),(.010,.49)],3);t=np.arange(n)*2*PI/n;o=[]
    for i,(r,h) in enumerate(pf):
        ar=1+.05*np.sin(3*t+h*9+ry)+.10*np.sin(9*t+ry)*np.exp(-((h-.43)/.07)**2);o.append(np.stack([r*ar*np.cos(-t),np.full(n,h),r*ar*np.sin(-t)*.86],1))
    R=rot(tumbado,ry,.05);P(Malla(*(lambda m:(m.V*s,m.F,m.U))(cose(o))).en((x,y,z),R),'lona','lona',.05)
    P(aro(.050,.0085,18,6).en(A([0,.438,0])*s@R.T+A([x,y,z]),R),'cabo','cabo2',soga=.0085)
FOG=(1.55,4.56)
def fogon(P):
    """fogón de ladrillo con su caldero: el tiro sube por el tubo hasta la chimenea de cubierta"""
    x,z=FOG;y=YS
    with P.en((x,y,z),ry=PI):
        P(caja((0,.05,0),(1.16,.10,1.02),b=.02),'roble','oscura');P(caja((0,.115,0),(1.12,.04,.98),b=.01),'hierro','plomo')
        # cuerpo: base, dos muros y espalda; la boca mira a crujía (+x)
        P(caja((0,.26,0),(1.04,.25,.90),b=.012,eje=0),'ladrillo','teja',.0,)
        for s in(1,-1):P(caja((0,.62,s*.375),(1.04,.47,.15),b=.012,eje=0),'ladrillo','teja',.0)
        P(caja((-.45,.62,0),(.14,.47,.62),b=.008,eje=2),'ladrillo','teja',.0);P(caja((0,.885,0),(1.10,.06,.96),b=.012,eje=0),'hierro','negro')
        # brasas y leña
        r=np.random.default_rng(5)
        for i in range(26):P(torno([(.001,-.02),(.022,-.012),(.026,.004),(.014,.020),(.001,.024)],7).en((r.uniform(-.25,.34),.392+.012*r.random(),r.uniform(-.24,.24)),rot(r.random()*6,r.random()*6,0),r.uniform(.8,1.5)),'luz' if i%3 else 'liso','rojo' if i%3 else 'negro',.2)
        for a,b,g in(((-.28,.42,-.18),(.30,.44,.12),.034),((-.25,.43,.16),(.28,.47,-.10),.030),((-.1,.50,-.2),(.1,.49,.2),.028)):P(tubo([a,(A(a)+b)/2+A([0,.012,.01]),b],[g,g*1.1,g*.9],9),'roble','oscura')
        for k in range(5):h=.10+.05*r.random();p=(r.uniform(-.14,.18),.47,r.uniform(-.13,.13));P(torno(suave([(.001,0),(.026,.02),(.022,h*.5),(.001,h)]),8).en(p),'luz','cera',.1)
        for s in(1,-1):P(tubo([(.50,.62,-.30*s),(.50,.62,.0)],.009,7),'hierro','hierro')
        for k in range(7):P(tubo([(-.35,.60,-.27+.09*k),(.50,.60,-.27+.09*k)],.010,7),'hierro','hierro')
        # caldero de cobre y olla
        P(torno(suave([(.001,.0),(.13,.008),(.185,.05),(.195,.13),(.180,.20),(.200,.215),(.200,.225),(.172,.222),(.180,.13),(.17,.06),(.001,.03)],2),28).en((.12,.915,-.14)),'cobre','cobre');P(torno([(.172,.165),(.172,.166),(.001,.167)],24).en((.12,.915,-.14)),'liso','cuero',.0)
        for i in range(7):t=i*.9;P(torno([(.001,-.012),(.022,0),(.001,.013)],7).en((.12+.10*math.cos(t),.915+.168,-.14+.11*math.sin(t))),'liso','ocre' if i%2 else 'verde',.2)
        w=np.linspace(0,PI,15);P(tubo([(.12+.0*math.sin(q),.915+.20+.12*math.sin(q),-.14+.195*math.cos(q)) for q in w],.008,8,(1,0,0)),'hierro','hierro')
        P(torno(suave([(.001,0),(.09,.004),(.125,.05),(.118,.12),(.10,.14),(.108,.15),(.095,.152),(.001,.150)],2),22).en((.18,.915,.24)),'hierro','negro');P(torno(suave([(.012,.15),(.020,.17),(.010,.185),(.001,.188)]),10).en((.18,.915,.24)),'hierro','negro')
        P(tubo([(.18,1.03,.13),(.26,1.05,.0),(.31,1.05,-.0)],.009,7),'hierro','negro') if False else None
        # tubo de humos, con su codo, hasta la fogonadura
        ax,az=FOG[0]-CHI[0],FOG[1]-CHI[1];top=float(yc(*CHI))-YS-.02
        P(torno([(.13,.90),(.135,.93),(.10,.98),(.085,1.0)],22).en((-.33,.0,-.02)),'hierro','negro');P(tubo(curva([(-.33,.96,-.02),(-.33,1.20,-.02),(-.325,1.42,-.03),(ax-.005,1.66,az+.01),(ax,1.90,az),(ax,top,az)],26),.082,18),'hierro','negro',.02)
        for q in((-.33,1.12,-.02),(ax,1.94,az)):P(aro(.084,.010,22,6).en(q),'hierro','hierro')
    # leñera al pie, y estante con la loza (dentro de su caja: hasta x=-.82, z 2.75..4.3)
    for i,(a,b,c) in enumerate(((0,0,.05),(.10,0,.052),(.20,0,.046),(.05,.085,.047),(.15,.088,.05),(.10,.17,.045))):P(tubo([(1.40+a,YS+.055+b,5.10),(1.40+a+.01,YS+.06+b,5.42)],[c*.96,c],9),'roble','oscura' if i%2 else 'costilla',.12)
def loza(P):
    # repisa contra la banda de babor-estribor, encima del fogón
    z0,z1=4.10,5.35;y=.72;zz=np.linspace(z0,z1,6)
    for h in(0,.34):
        p=A([[-(mp(z,y+h)-.13),y+h,z] for z in zz]);P(barre(p,redondo(.24,.028,.008),(0,1,0)),'roble','roble2');P(barre(p+A([.115,.030,0]),redondo(.018,.045,.006)),'roble','roble2')
        for z in(z0+.03,z1-.03):x=-(mp(z,y+h)-.13);P(caja((x-.05,y+h-.06,z),(.20,.12,.030),b=.008),'roble','oscura')
    r=np.random.default_rng(6)
    for i,z in enumerate(np.linspace(z0+.12,z1-.12,7)):
        x=-(mp(z,y)-.14);c=('loza','loza','cobre','verde','loza','roble','loza')[i];m='cobre' if c=='cobre' else 'liso'
        if i%2==0:
            for k in range(3):P(torno(suave([(.001,0),(.055,.002),(.085,.018),(.082,.022),(.055,.008),(.001,.006)],2),18).en((x,y+.016+k*.011,z)),'liso','loza',.05)
        else:P(torno(suave([(.001,0),(.045,.003),(.058,.05),(.040,.11),(.030,.14),(.036,.155),(.030,.156),(.001,.15)],2),16).en((x,y+.015,z)),m,c,.05)
        x=-(mp(z,y+.34)-.14);P(torno(suave([(.001,0),(.036,.002),(.040,.07),(.043,.085),(.037,.085),(.034,.012),(.001,.010)],2),14).en((x,y+.355,z)),'liso' if i%3 else 'cobre','loza' if i%3 else 'cobre',.08);P(tubo(curva([(x+.040,y+.37,z),(x+.068,y+.385,z),(x+.068,y+.41,z),(x+.040,y+.425,z)],9),.0055,6,(0,0,1)),'liso' if i%3 else 'cobre','loza' if i%3 else 'cobre')
def coy(P,sx,z0,z1,y=.62,x=1.62):
    """coy de lona con la manta puesta, sus rabizas y su argolla en el bao"""
    n=33;z=np.linspace(z0,z1,n);k=np.linspace(-1,1,n);yy=y+.34*k**2;G=[]
    for i in range(n):a=.34*(1-abs(k[i])**5)+.025;G.append([[sx*x+a*q,yy[i]+.17*(q*q-1)*(1-k[i]**4)+.006*math.sin(q*9+i*.7),z[i]] for q in np.linspace(-1,1,13)])
    P(lamina(A(G),.010),'lona','lona',.02)
    M=[]
    for i in range(6,21):a=.31*(1-abs(k[i])**5);M.append([[sx*x+a*q,yy[i]+.17*(q*q-1)*(1-k[i]**4)+.052*(1-abs(q)**4)+.010*math.sin(i*1.1+q*4),z[i]] for q in np.linspace(-1,1,13)])
    P(lamina(A(M),.030),'lana','azul' if sx>0 else 'rojo',.03);i=26;P(barre([[sx*x+d,yy[i]-.05,z[i]] for d in np.linspace(-.17,.17,9)],[(.055*math.cos(t),.10*math.sin(t)) for t in np.arange(14)*2*PI/14],(0,1,0),[.45,.85,1,1.04,1.02,1.04,1,.85,.45]),'lona','blanco',.02)
    for e in(0,-1):
        s=-1 if e==0 else 1;yk=y+.34+.24;zk=z[e]+s*.34
        for q in np.linspace(-1,1,9):P(tubo(curva([(sx*x+.028*q*1.0,yy[e]+.0,z[e]),(sx*x+.035*q,(yy[e]+yk)/2-.01,(z[e]+zk)/2),(sx*x,yk,zk)],6),.0035,5),'cabo','cabo2')
        P(aro(.024,.006,16,6).en((sx*x,yk,zk),rot(0,0,PI/2)),'hierro','hierro');soga(P,[(sx*x,yk+.02,zk+s*.015),(sx*x,(yk+float(yc(x,zk)))/2,zk+s*.05),(sx*x,float(yc(x,zk))-.15,zk+s*.09)],.011,'cabo',8)
BOMBA_=(.62,2.65)
def bomba(P):
    bx,bz=BOMBA_
    with P.en((bx,YS,bz)):
        P(caja((0,.02,0),(.34,.04,.34),b=.012),'roble','oscura');P(torno(suave([(.135,.03),(.140,.05),(.105,.09),(.100,.40),(.098,.80),(.120,.84),(.122,.90),(.098,.915),(.080,.915),(.078,.80)],2),20).en((0,0,0)),'roble','roble',.02)
        for y in(.13,.40,.70):P(torno([(.096,y-.018),(.1105,y-.018),(.1105,y+.018),(.096,y+.018)],26),'hierro','hierro')
        P(tubo(curva([(.06,.70,0),(.19,.70,0),(.27,.68,0),(.33,.60,0)],14),[.040]*11+[.042,.050,.052],14),'cobre','cobre')
        P(tubo([(0,.80,0),(0,1.12,0)],.014,10,(0,0,1)),'hierro','hierro2')
        for s in(-1,1):P(barre([[s*.052,.78,-.10],[s*.052,.95,-.15],[s*.052,1.12,-.17],[s*.052,1.165,-.17]],redondo(.020,.070,.007),(1,0,0)),'hierro','hierro')
        P(tubo([(-.080,1.12,-.17),(.080,1.12,-.17)],.016,12),'hierro','hierro2');P(caja((0,.80,-.105),(.135,.10,.045),b=.008),'hierro','hierro')
        # canal de madera que lleva el agua a la banda
        P(cose([[(.30+.0,.30,z),(.36,.30,z),(.36,.32,z),(.30,.32,z)] for z in(-.05,.05)]),'roble','roble') if False else None
    cubo(P,bx+.36,YS+.0,bz+.02,k=.92,ry=.8)
    with P.grupo('palanca'):
        with P.en((bx,YS+1.12,bz-.17)):P(tubo([(0,.0,.20),(0,.006,.17),(0,.012,0),(0,.02,-.40),(0,.0,-.72),(0,0,-.745)],[.014,.022,.030,.027,.022,.012],14),'roble','claro',.03);P(torno([(.030,-.028),(.036,-.022),(.036,.022),(.030,.028)],14).en((0,.012,0),rot(0,0,PI/2)),'hierro','hierro');P(tubo([(-.205,0,-.72),(-.195,0,-.72),(-.10,0,-.72),(0,0,-.72),(.10,0,-.72),(.195,0,-.72),(.205,0,-.72)],[.010,.018,.021,.024,.021,.018,.010],14),'roble','oscura')
def mesa_cartas(P):
    # mesa de cartas, atornillada al piso, con su reborde para que nada se caiga con la mar
    y=YS+.76
    for k in range(4):P(caja((0,y,-4.85-.30+.2*k),(1.06,.045,.197),b=.008),'roble','roble2',.05)
    for s in(1,-1):P(caja((s*.535,y+.018,-4.85),(.026,.075,.86),b=.008),'roble','oscura');P(caja((0,y+.018,-4.85+s*.415),(1.06,.075,.026),b=.008),'roble','oscura');P(caja((0,y-.085,-4.85+s*.33),(.88,.11,.026),b=.006),'roble','oscura')
    P(caja((.12,y-.085,-4.504),(.36,.075,.012),b=.005),'roble','roble');P(torno([(.010,0),(.015,.012),(.001,.018)],12).en((.12,y-.085,-4.498),rot(PI/2)),'bronce','bronce')
    pf=suave([(.036,0),(.050,.02),(.050,.05),(.026,.09),(.034,.16),(.052,.30),(.040,.46),(.026,.54),(.044,.58),(.044,.61)],3)
    for sx in(-.44,.44):
        for sz in(-.31,.31):P(torno(pf,16).en((sx,YS,-4.85+sz)),'roble','oscura',.04);P(caja((sx,y-.085,-4.85+sz),(.075,.13,.075),b=.010),'roble','oscura')
    t=y+.024   # sobre la mesa (la carta de verdad la pone el juego)
    P(torno([(.046,0),(.050,.006),(.046,.030),(.050,.036),(.018,.040),(.014,.055),(.020,.058),(.001,.05)],16).en((-.42,t,-5.14)),'liso','loza');P(tubo([(-.42,t+.045,-5.14),(-.38,t+.14,-5.20),(-.335,t+.22,-5.27)],[.003,.002,.001],6),'lana','blanco')
    # compás de puntas, regla, catalejo, libro de a bordo, reloj de arena, sextante
    for s in(1,-1):P(tubo([(.06,t+.012,-4.70),(.06+s*.028,t+.010,-4.78),(.06+s*.042,t+.006,-4.86)],[.0055,.0045,.001],8),'bronce','bronce')
    P(torno([(.011,-.007),(.011,.007)],12).en((.06,t+.012,-4.70)),'bronce','bronce');P(caja((-.10,t+.010,-4.66),(.34,.007,.034),rot(0,-.22,0),.002),'roble','claro')
    a=A([.44,t+.034,-5.12]);d=nz(A([-.30,0,.95]));P(torno([(.030,-.21),(.034,-.205),(.034,-.03),(.031,-.025),(.031,.10),(.027,.105),(.027,.20),(.032,.205),(.032,.225),(.001,.226)],20).en(a,np.stack([nz(np.cross(d,[0,1.,0])),d,nz(np.cross(np.cross(d,[0,1.,0]),d))],1)),'bronce','bronce');P(torno([(.0355,-.17),(.0355,-.05)],20).en(a,np.stack([nz(np.cross(d,[0,1.,0])),d,nz(np.cross(np.cross(d,[0,1.,0]),d))],1)),'lona','cuero')
    with P.en((.36,t,-4.62),ry=.25):P(caja((0,.022,0),(.19,.036,.25),b=.004),'liso','papel',.02);P(caja((-.004,.0425,0),(.204,.007,.264),b=.003),'liso','cuero');P(caja((-.004,.0035,0),(.204,.007,.264),b=.003),'liso','cuero');P(caja((-.102,.022,0),(.010,.040,.264),b=.004),'liso','cuero');P(caja((.045,.047,.0),(.012,.003,.27),b=.001),'lona','rojo')
    with P.en((-.44,t,-4.60)):
        for h in(0,.135):P(torno([(.036,h),(.040,h+.004),(.040,h+.010),(.036,h+.014)],16),'roble','oscura')
        P(torno(suave([(.024,.014),(.026,.035),(.004,.072),(.026,.112),(.024,.136)],3),14),'vidrio','negro');P.p[-1]=(*P.p[-1][:6],.25);P(torno([(.020,.016),(.018,.034),(.002,.052)],12),'liso','ocre')
        for q in range(3):P(tubo([(.034*math.cos(q*2.1),.012,.034*math.sin(q*2.1)),(.034*math.cos(q*2.1),.138,.034*math.sin(q*2.1))],.0035,6),'roble','oscura')
    P(torno([(.055,0),(.058,.006),(.050,.012),(.014,.016),(.014,.045),(.020,.05),(.020,.075),(.014,.076)],18).en((-.22,t,-5.17)),'bronce','bronce');P(torno([(.013,.05),(.013,.17),(.008,.175)],12).en((-.22,t,-5.17)),'liso','cera');P(torno(suave([(.001,.178),(.011,.195),(.007,.215),(.001,.245)]),10).en((-.22,t,-5.17)),'luz','cera',0)
    # taburete
    with P.en((-.05,YS,-4.05),ry=.1):
        P(torno(suave([(.001,.405),(.17,.410),(.195,.425),(.195,.445),(.185,.455),(.05,.445),(.001,.443)],2),26),'roble','roble');
        for q in range(4):a=q*PI/2+PI/4;P(tubo([(.12*math.cos(a),.42,.12*math.sin(a)),(.145*math.cos(a),.22,.145*math.sin(a)),(.17*math.cos(a),.0,.17*math.sin(a))],[.016,.024,.015],10),'roble','oscura')
def cojines(P):
    def cojin(x0,x1,y,z,d,h,col,nx=0,nz_=3):
        nx=nx or max(2,int((x1-x0)/.2));U=np.linspace(0,1,nx*6+1);W=np.linspace(0,1,nz_*6+1);G=[]
        for q in U:
            f=[]
            for k in W:b=min(1.,min(q*nx*1.,(1-q)*nx*1.,k*nz_,(1-k)*nz_)*2.2)**.5;pu=abs(math.sin(PI*q*nx)*math.sin(PI*k*nz_))**.45;f.append((x0+(x1-x0)*q,y+h*(.35+.35*b+.30*pu*b),z-d/2+d*k))
            G.append(f)
        G=A(G);B=G.copy();B[...,1]=y;n,l=G.shape[:2];F=[];ring=lambda i:[(i,j) for j in range(l)];V=np.r_[G.reshape(-1,3),B.reshape(-1,3)];M=lamina(G,.01);k=n*l;M.V[k:]=B.reshape(-1,3);P(M,'lana',col,.02)
        for i in range(1,nx):
            for j in range(1,nz_):P(torno([(.012,0),(.013,.006),(.001,.011)],10).en((x0+(x1-x0)*i/nx,y+h*.70,z-d/2+d*j/nz_)),'lana',col,.1)
    return cojin
def globo_y_libros(P,y):
    P(torno(suave([(.075,0),(.085,.01),(.03,.025),(.018,.06),(.03,.075)],2),18).en((0,y,-7.35)),'roble','oscura');P(torno([(.115*math.sin(q),.195-.115*math.cos(q)) for q in np.linspace(.02,PI-.02,16)],28).en((0,y,-7.35),rot(0,.4,.35)),'liso','papel',.02);P(aro(.130,.007,32,7).en((0,y+.195,-7.35),rot(0,0,1.25)),'bronce','bronce')
    for i,(x,h,g,c) in enumerate(((-.62,.24,.045,'cuero'),(-.57,.21,.04,'verde'),(-.525,.25,.05,'rojo'),(-.475,.20,.035,'azul'),(-.432,.23,.045,'cuero'))):P(caja((x,y+h/2,-7.30),(g-.003,h,.17),b=.006),'liso',c,.05);P(caja((x,y+h/2+.004,-7.296),(g-.014,h-.008,.170),b=.003),'liso','papel',.03);[P(caja((x,y+h*q,-7.215),(g+.001,.006,.004),b=.001),'bronce','bronce') for q in(.2,.8)]
    for i,(x,z,rr) in enumerate(((.48,-7.25,.15),(.55,-7.30,.05),(.515,-7.27,-.1))):R=rot(0,rr,PI/2);P(torno([(.024,-.24),(.027,-.24),(.027,.24),(.024,.24)],14).en((x,y+.03+(.045 if i==2 else 0),z),R@rot(0,0,0)),'liso','papel',.06);P(aro(.028,.004,14,5).en((x,y+.03+(.045 if i==2 else 0),z),R),'lona','rojo')
    P(torno(suave([(.001,0),(.055,.003),(.060,.04),(.050,.10),(.018,.15),(.016,.21),(.020,.215),(.014,.225),(.001,.225)],2),18).en((.80,y,-7.30)),'liso','verde');P(torno(suave([(.001,0),(.028,.003),(.006,.012),(.005,.05),(.028,.075),(.030,.115),(.026,.115),(.001,.07)],2),14).en((.90,y,-7.22)),'bronce','plomo')
def litera(P):
    # litera
    P(caja((-1.44,YS+.40,-4.75),(.74,.045,1.96),b=.012),'roble','roble2');P(caja((-1.085,YS+.31,-4.75),(.036,.60,1.98),b=.012),'roble','oscura')
    for i in range(3):z=-4.75+(i-1)*.64;P(caja((-1.062,YS+.22,z),(.020,.30,.56),b=.010),'roble','roble2',.04);P(torno([(.010,0),(.016,.012),(.001,.02)],12).en((-1.050,YS+.30,z),rot(0,0,-PI/2)),'bronce','bronce')
    for z in(-5.73,-3.77):P(caja((-1.43,YS+.38,z),(.74,.76,.036),b=.014),'roble','oscura')
    def colcha(x0,x1,z0,z1,y,h,mat,col,ar=.012):
        G=[]
        for q in np.linspace(0,1,30):
            f=[]
            for k in np.linspace(0,1,14):b=min(1.,min(q,1-q)*9,min(k,1-k)*7)**.5;f.append((x0+(x1-x0)*k,y+h*b+ar*math.sin(q*17+k*3)*b*math.sin(k*5+1),z0+(z1-z0)*q))
            G.append(f)
        G=A(G);M=lamina(G,.01);M.V[G.shape[0]*G.shape[1]:]=np.stack([G[...,0],np.full(G.shape[:2],y-.005),G[...,2]],-1).reshape(-1,3);P(M,mat,col,.02)
    colcha(-1.78,-1.11,-5.70,-3.80,YS+.425,.13,'lona','blanco',.003);colcha(-1.785,-1.105,-5.68,-4.42,YS+.53,.055,'lana','azul',.012);colcha(-1.78,-1.11,-4.50,-4.34,YS+.55,.055,'lona','blanco',.006);colcha(-1.70,-1.18,-4.16,-3.84,YS+.54,.12,'lona','blanco',.008)
def percha(P):
    P(caja((-.75,1.02,-3.292),(.62,.07,.022),b=.007),'roble','oscura')
    for x in(-.95,-.75,-.55):P(tubo(curva([(x,1.02,-3.30),(x,1.03,-3.36),(x,1.07,-3.375)],7),[.012,.012,.011,.010,.010,.011,.013],9),'roble','claro')
    G=[]
    for q in np.linspace(0,1,18):
        f=[];h=1.03-.92*q;an=.10+.16*min(1,q*3.)**.6+.05*q
        for k in np.linspace(-1,1,17):f.append((-.75+an*k,h-.02*abs(k)*(q<.2),-3.355-.055*(1-k*k)*(.6+.5*min(q*4,1))-.012*math.sin(k*11+q*2)*q*1.8))
        G.append(f)
    M=lamina(A(G),.02);M.V[18*17:]=M.V[:18*17]*A([1,1,0])+A([0,0,-3.318]);P(M,'lana','azul',.02)
    for i in range(6):q=.12+.11*i;P(torno([(.010,0),(.011,.004),(.001,.007)],10).en((-.765,1.03-.92*q,-3.355-.058*(.6+.5*min(q*4,1))-.004),rot(-PI/2)),'bronce','bronce')
    for s in(1,-1):P(tubo(curva([(-.75+s*.20,.86,-3.36),(-.75+s*.265,.66,-3.375),(-.75+s*.27,.42,-3.385),(-.75+s*.25,.30,-3.39)],12),[.040,.045,.045,.044,.043,.042,.041,.041,.042,.046,.050,.050],12),'lana','azul',.02);P(torno([(.050,-.03),(.055,-.028),(.055,.028),(.050,.03)],14).en((-.75+s*.25,.315,-3.39)),'lana','rojo')
# ---- carpintería: el banco, la herramienta en su sitio y las tablas en su estante
BAN=(-3.35,-1.35)
def banco(P):
    z0,z1=BAN;zc=(z0+z1)/2;x1=-(mp(zc,.1))+.70;x0=x1-.66;y=YS+.86;x=(x0+x1)/2
    for k in range(3):P(caja((x0+.11+.22*k,y-.035,zc),(.217,.07,z1-z0),b=.010),'roble','claro',.07)
    for z in(z0+.22,z1-.22):
        for q in(x0+.10,x1-.09):P(caja((q,YS+.40,z),(.10,.80,.10),b=.014),'roble','roble2',.05)
        P(caja((x,YS+.22,z),(.50,.09,.05),b=.010),'roble','roble2');P(caja((x,y-.12,z),(.58,.10,.06),b=.010),'roble','roble2')
    for q in(-.18,0,.18):P(caja((x+q,YS+.285,zc),(.17,.030,1.6),b=.008),'roble','forro',.1)   # balda
    # prensa de madera, con su husillo
    P(caja((x1+.035,y-.19,z1-.38),(.055,.34,.24),b=.014),'roble','oscura');P(tubo([(x1-.02,y-.20,z1-.38),(x1+.17,y-.20,z1-.38)],.026,12,(0,1,0)),'roble','roble2');P(tubo([(x1+.150,y-.36,z1-.38),(x1+.150,y-.04,z1-.38)],[.013,.013],9,(0,0,1)),'roble','claro')
    for s in(1,-1):P(torno([(.012,-.012),(.021,0),(.012,.012)],10).en((x1+.150,y-.20+s*.165,z1-.38)),'roble','claro')
    # el tablón a medio cortar, la sierra metida en el corte y el parche ya marcado
    P(caja((x+.02,y+.020,zc-.10),(.24,.038,1.30),b=.005),'roble','claro',.03);P(caja((x+.02,y+.0405,zc+.30),(.24,.002,.004),b=.0005),'liso','negro',0)
    P(tubo([(x-.08+.02*k,y+.0405,zc+.05+.10*math.sin(k*1.1)*.35) for k in range(9)],.0018,4),'liso','rojo',0)
    def serrucho(o,R):
        with P.en(o,R):
            P(cose([[(0,.0,0),(.0,.115,0),(.52,.055,0),(.52,.0,0)][::1] and [(0,0,d),(0,.115,d),(.52,.055,d),(.52,0,d)] for d in(-.0012,.0012)]),'hierro','plomo');P(barre(curva([(.03,.02,0),(-.06,.0,0),(-.115,.05,0),(-.075,.13,0),(.03,.11,0)],14),redondo(.026,.024,.008),(0,0,1)),'roble','oscura')
    serrucho((x+.02-.05,y+.052,zc+.30),rot(0,0,0)@rot(0,0,-.28)@rot(0,PI*0,0))
    # cepillo, mazo, formones, escuadra, estopa y bote de sebo
    with P.en((x-.02,y,z0+.28),ry=1.35):
        P(caja((0,.040,0),(.26,.064,.070),b=.010),'roble','roble2');P(caja((-.02,.095,0),(.075,.085,.016),rot(0,0,.6),.005),'roble','claro');P(caja((-.035,.100,.0),(.008,.12,.045),rot(0,0,-.6),.002),'hierro','plomo');P(tubo(curva([(.085,.065,0),(.10,.12,0),(.07,.135,0)],8),.013,8,(0,0,1)),'roble','claro')
    with P.en((x-.16,y,zc+.55),ry=.5):P(tubo([(0,.045,-.05),(0,.045,.26)],.014,9),'roble','claro');P(torno([(.040,-.075),(.052,-.06),(.052,.06),(.040,.075)],14).en((0,.052,-.08),rot(0,0,PI/2)),'roble','oscura')
    for i in range(3):P(tubo([(x-.22+.045*i,y+.013,z1-.62),(x-.22+.045*i,y+.013,z1-.50)],[.012,.015],8),'roble','claro',.1);P(caja((x-.22+.045*i,y+.011,z1-.42),(.014+.005*i,.004,.17),b=.001),'hierro','plomo')
    P(caja((x+.20,y+.006,zc+.62),(.022,.010,.30),b=.002),'roble','oscura');P(caja((x+.10,y+.005,zc+.77),(.20,.006,.026),b=.002),'hierro','plomo')
    P(torno(suave([(.001,0),(.055,.002),(.060,.06),(.052,.085),(.047,.084),(.050,.02),(.001,.018)],2),18).en((x-.20,y,z0+.60)),'liso','teja');P(torno([(.047,.055),(.047,.058),(.001,.062)],16).en((x-.20,y,z0+.60)),'liso','crema')
    # virutas y serrín
    r=np.random.default_rng(21)
    for i in range(46):
        on=i<14;px=r.uniform(x0+.1,x1-.05) if on else r.uniform(x1-.25,x1+.55);pz=r.uniform(z0+.1,z1-.1) if on else r.uniform(z0+.2,z1);py=y if on else YS;n=int(r.integers(8,15));g=r.uniform(.008,.017);w=r.uniform(.010,.020);t=np.linspace(0,r.uniform(1.2,2.2)*2*PI,n);G=[[(g*(1-.03*k)*math.cos(q),g*(1-.03*k)*math.sin(q),e+k*.0016) for e in(-w,w)] for k,q in enumerate(t)];P(lamina(A(G),.0008).en((px,py+g+.002,pz),rot(0,r.uniform(0,6),0)),'roble','claro',.15)
    # tablero de herramienta en el costado: sierra de arco, azuela, barrenas, martillo, compás
    yy=np.linspace(.42,1.20,5);zz=np.linspace(z0+.12,z1-.12,7)
    for a,b in zip(yy[:-1],yy[1:]):P(cose([[(-(mp(z,a)-.012),a+.003,z),(-(mp(z,b)-.012),b-.003,z),(-(mp(z,b)-.036),b-.003,z),(-(mp(z,a)-.036),a+.003,z)] for z in zz]),'roble','forro',.08)
    t=lambda z,h:A([-(mp(z,h)-.055),h,z])
    def cuelga(z,h):
        p=t(z,h);P(tubo([p+A([-.02,0,0]),p+A([.03,.012,0])],.006,6),'hierro','hierro');return p+A([.015,0,0])
    p=cuelga(z0+.42,1.06);q=lambda y,z:p+A([.0,y,z])   # sierra de arco
    P(tubo([q(-.02,-.24),q(-.22,-.24),q(-.42,-.24)],.012,8,(0,0,1)),'roble','claro');P(tubo([q(-.02,.24),q(-.22,.24),q(-.42,.24)],.012,8,(0,0,1)),'roble','claro');P(tubo([q(-.21,-.24),q(-.21,.24)],.010,8),'roble','claro');P(tubo([q(-.03,-.24),q(-.03,.24)],.005,6),'cabo','cabo');P(caja(q(-.40,0),(.002,.030,.47),b=.0006),'hierro','plomo')
    p=cuelga(z0+.92,1.10);P(tubo([p,p-A([0,.30,0]),p-A([-.02,.52,0])],[.011,.014,.013],9,(0,0,1)),'roble','claro');P(cose([[(p[0]+a,p[1]-.0+b,p[2]+c*w) for a,b,c in((0,.02,-1),(0,.02,1),(.012,.0,1),(.012,.0,-1))] for w,p in((.022,p),(.035,p+A([.05,-.03,0])),(.050,p+A([.10,-.10,0])))]),'hierro','hierro')   # azuela
    for i in range(3):   # barrenas
        p=cuelga(z0+1.16+.13*i,1.02);P(tubo([p+A([0,0,-.06-.01*i]),p+A([0,0,.06+.01*i])],[.011,.011],9),'roble','oscura');w=np.linspace(0,5*2*PI,50);P(tubo([p-A([0,.02+.30*k/49,0])+A([math.cos(e)*.005,0,math.sin(e)*.005]) for k,e in enumerate(w)],.004+.0008*i,6,(0,0,1)),'hierro','hierro')
    p=cuelga(z0+1.62,1.08);P(tubo([p,p-A([0,.30,0])],[.011,.014],9,(0,0,1)),'roble','claro');P(caja(p+A([0,.01,.01]),(.032,.036,.115),b=.007),'hierro','hierro')
    p=cuelga(z0+1.80,.98)
    for s in(1,-1):P(tubo([p,p-A([0,.14,-s*.03]),p-A([0,.27,-s*.035])],[.007,.006,.0015],7,(1,0,0)),'hierro','hierro2')
    # debajo: cajón de clavos, estopa, brea en su puchero
    cajon_abierto(P,x-.02,YS+.302,z0+.42,(.34,.16,.30));r=np.random.default_rng(9)
    for i in range(26):P(tubo([A([0,0,0]),A([.0,.0,.075])],[.0045,.002],5).en((x-.02+r.uniform(-.12,.12),YS+.36+.04*r.random(),z0+.42+r.uniform(-.09,.05)),rot(r.uniform(-.4,.4),r.uniform(0,6),0)),'hierro','hierro')
    for i in range(3):P(tubo(A([(x-.04+.09*math.cos(q*1.9+i)*(1+.1*i),YS+.36+.035*i+.02*math.sin(q*3),zc+.12+.11*math.sin(q*1.9+i)) for q in np.linspace(0,9,36)]),.026,6),'cabo','cabo2',.08,soga=.026)
    P(torno(suave([(.001,.0),(.085,.006),(.115,.06),(.108,.13),(.085,.16),(.092,.17),(.080,.170),(.095,.12),(.10,.06),(.001,.03)],2),20).en((x,YS+.30,z1-.32)),'hierro','negro');P(torno([(.093,.115),(.093,.116),(.001,.118)],18).en((x,YS+.30,z1-.32)),'liso','negro',0);P(tubo([(x+.02,YS+.36,z1-.32),(x+.10,YS+.66,z1-.24)],.011,8,(0,0,1)),'roble','claro')
def cajon_abierto(P,x,y,z,t,ry=0.):
    a,h,b=t
    with P.en((x,y,z),ry=ry):
        P(caja((0,.012,0),(a-.02,.022,b-.02)),'roble','forro')
        for s in(1,-1):P(caja((0,h/2,s*(b/2-.010)),(a,h,.020),b=.004,eje=0),'roble','forro',.1);P(caja((s*(a/2-.010),h/2,0),(.020,h,b-.042),b=.004,eje=2),'roble','forro',.1)
TAB=(-3.00,-.98)
def tablas_de_obra(P):
    z0,z1=TAB;r=np.random.default_rng(17)
    for z in(z0+.22,z1-.22):
        P(barre([[mp(z,h)-.07,h,z] for h in np.linspace(YS+.05,1.0,7)],redondo(.09,.08,.012),(0,0,1)),'roble','oscura')
        for h in(YS+.16,-.08,.44):x=mp(z,h);P(caja((x-.24,h-.035,z),(.42,.07,.08),b=.012),'roble','oscura');P(caja((x-.44,h+.075,z),(.05,.20,.07),b=.012),'roble','oscura')
    for j,h in enumerate((YS+.16,-.08,.44)):
        for i in range(4-j%2):
            a=[mp(z,h)-.09-.080*i for z in(z0+.22,z1-.22)];l=r.uniform(1.72,2.05);d=r.uniform(-.08,.08);an=r.uniform(.17,.24);R=rot(0,math.atan2(a[1]-a[0],z1-z0-.44),0);P(caja(((a[0]+a[1])/2,h+an/2+.002,(z0+z1)/2+d),(.045+.006*(i%2),an,l),R@rot(0,0,-.05),.006),'roble',('claro','forro','roble','claro')[(i+j)%4],.12)
    # parches cortados y planchas de plomo al pie
    for i in range(3):P(caja((mp(-.9,YS+.2)-.20-.045*i,YS+.17,-1.13+.02*i),(.032,.33,.27),rot(0,.05*i,-.16),.006),'roble','claro' if i else 'forro',.1)
# ---- pañol de pólvora
PV=dict(x=1.0,z=-3.15,p=(-4.62,-3.92))
def polvora(P):
    x0,z1=PV['x'],PV['z'];pa,pb=PV['p'];t=lambda x,z:largo(x,z)-.12
    pared(P,(x0,ZA+.03),(x0,z1),YS,t,(pa-ZA-.03,pb-ZA-.03),'crema' if False else 'roble',tr=(-.42,1.25),alto=1.92);xb=mp(z1,.6)
    n=10
    for i in range(n):
        a=x0+(xb-x0)*i/n;b=x0+(xb-x0)*(i+1)/n;m=(a+b)/2
        if 1.42<m<1.86:
            for lo,hi in((fondo_(m,z1),.52),(.94,t(m,z1))):P(caja((m,(lo+hi)/2,z1),(b-a-.004,hi-lo,.045),b=.009,eje=1),'roble','roble',.1)
        else:lo=fondo_(b,z1);P(caja((m,(lo+t(m,z1))/2,z1),(b-a-.004,t(m,z1)-lo,.045),b=.009,eje=1),'roble','roble',.1)
    # la luz entra por un vidrio: el farol se queda fuera
    P(caja((1.64,.73,z1),(.42,.40,.012)),'vidrio','negro',0);P.p[-1]=(*P.p[-1][:6],.25)
    for d in(-.225,.225):P(caja((1.64+d,.73,z1),(.05,.50,.085),b=.010),'roble','oscura');P(caja((1.64,.73+d,z1),(.50,.05,.085),b=.010),'roble','oscura')
    P(caja((1.64,.485,z1+.10),(.34,.035,.17),b=.010),'roble','oscura');farol(P,1.64,.503+.02,z1+.11,.9,True)
    hoja_puerta(P,(x0+.05,YS,pb-.01),0.10,.66,1.84,1)
    # forro de plomo en el suelo, y estante con los cartuchos de lanilla ya hechos
    zz=np.linspace(ZA+.08,z1-.05,8);P(cose([[(x0+.05,YS+.002,z),(mp(z,YS)-.02,YS+.002,z),(mp(z,YS)-.02,YS+.008,z),(x0+.05,YS+.008,z)] for z in zz]),'hierro','plomo',.03)
    r=np.random.default_rng(31)
    for h in(-.05,.36,.77):
        zz=np.linspace(-5.25,z1-.10,7);p=A([[mp(z,h)-.17,h,z] for z in zz]);P(barre(p,redondo(.30,.030,.008),(0,1,0)),'roble','roble2');P(barre(p+A([-.145,.045,0]),redondo(.018,.075,.006),(0,1,0)),'roble','oscura')
        for z in np.arange(-5.17,z1-.17,.118):
            for d in(.085,.225):
                x=mp(z,h)-.02-d;hh=r.uniform(.20,.225);P(torno(suave([(.001,0),(.044,.004),(.048,.04),(.048,hh-.035),(.030,hh-.012),(.016,hh),(.026,hh+.020),(.018,hh+.026),(.001,hh+.022)],2),11).en((x+r.uniform(-.005,.005),h+.015,z)),'lana',('crema','lona','lona2')[int(r.integers(3))],.06);P(aro(.018,.0045,12,5).en((x,h+.015+hh,z)),'cabo','cabo2')
    for x,z,k in((1.30,-5.06,.0),(1.72,-5.05,1.),(1.36,-4.92+.27*0+.30*0,2.)):
        if k==2.:continue
        barrilillo(P,x,YS+.008,z,k)
    barrilillo(P,1.52,YS+.008+.44,-5.05,2.)
    P(tubo([(1.75,YS+.47,-5.0),(1.62,YS+.475,-4.86)],[.011,.013],8),'roble','claro');G=[[(.05*math.cos(w)*(1-.25*q),.05*math.sin(w)*(1-.25*q)+.052,-.10+.20*q) for w in np.linspace(PI,2*PI,9)] for q in np.linspace(0,1,6)];P(lamina(A(G),.003).en((1.83,YS+.455,-5.09),rot(0,-2.4,0)),'cobre','cobre')
def barrilillo(P,x,y,z,ry):
    """barril de pólvora: pequeño y con cinchos de cobre, que no hacen chispa"""
    n0=len(P.p);barril(P,x,y,z,.17,.44,None,False,'claro',ry)
    for i in range(n0,len(P.p)):
        q=P.p[i]
        if q[1]=='hierro':P.p[i]=(q[0],'cobre',*q[2:5],np.clip(K['cobre']*1.05,0,1),q[6])
# ---- bodega
CAR=(-1.2,-.70,1.2,1.60)
def bodega(P):
    x0,z0,x1,z1=CAR
    for x in(x0+.05,x1-.05):P(caja((x,YS+.045,(z0+z1)/2),(.10,.09,z1-z0),b=.014),'roble','oscura')
    for z in np.linspace(z0+.05,z1-.05,5):P(caja((0,YS+.035,z),(x1-x0-.2,.06,.10),b=.012),'roble','roble2',.08)
    for x in(x0-.10,x1+.10):
        for z in(z0+.15,(z0+z1)/2,z1-.15):P(torno([(.034,0),(.034,.008),(.014,.014)],12).en((x,YS,z)),'hierro','hierro');P(aro(.036,.008,18,7).en((x,YS+.040,z),rot(PI/2,.6*z,0)),'hierro','hierro')
    for z in(z0-.16,z1+.12):   # puntales de crujía
        P(barre([[0,y,z] for y in(YS,YS+.2,.5,1.3,float(yc(0,z))-.18)],redondo(.15,.15,.03,2),(0,0,1),[1.15,1,1,1,1.12]),'roble','roble2',.04) if abs(z-(z0-.16))>.01 else None
    # respetos y carga menuda arrimados al costado, entre vía y vía
    for s,z,t in((1,.28,(.42,.34,.56)),(1,.28,(.36,.26,.44)),(-1,1.60,(.44,.40,.52))):
        pass
    cajon(P,mp(.25,YS+.15)-.30,YS,.22,(.44,.36,.56),.04);cajon(P,mp(.25,YS+.45)-.31,YS+.365,.20,(.36,.26,.42),-.12,'claro');cajon(P,-(mp(1.6,YS+.15)-.30),YS,1.60,(.46,.40,.54),-.06)
    saco(P,-(mp(.25,YS+.1)-.34),YS,.02,1.0,.4);saco(P,-(mp(.25,YS+.1)-.38),YS,.42,.95,2.2);aduja(P,mp(1.6,YS)-.42,1.62,.26,5,.028,YS)
    # agua y víveres contra el mamparo del rancho
    for i,(x,h) in enumerate(((1.92,0),(2.50,0))):barril(P,x,YS+.02,3.56,.28,.74,None,False,'roble',i*1.3)
    P(torno([(.018,-.03),(.018,.05),(.012,.055)],10).en((1.92,YS+.13,3.27),rot(-PI/2)),'bronce','bronce');cubo(P,1.90,YS,3.10,k=.9)
    for q in((-1.88,3.62,1.05,.3),(-2.34,3.52,1.,1.7),(-2.72,3.66,.92,2.6),(-2.12,3.20,.9,.9)):saco(P,q[0],YS,q[1],q[2],q[3])
    saco(P,-2.12,YS+.40,3.58,.82,1.2,.3)
    # jamones y ristras colgados de los baos
    for i,(x,z) in enumerate(((-1.75,2.75),(-2.05,2.75),(-2.38,2.75))):
        y=float(yc(x,z))-.20;soga(P,[(x,y,z),(x,y-.12,z)],.006,'cabo2')
        if i<2:P(torno(suave([(.004,-.42),(.050,-.40),(.085,-.32),(.080,-.20),(.045,-.08),(.022,-.03),(.024,.0),(.006,.01)],3),14,.72).en((x,y-.12,z),rot(0,i*.8,.06)),'liso','cuero',.06)
        else:
            for k in range(9):P(torno(suave([(.004,-.035),(.030,-.02),(.032,.006),(.012,.026),(.004,.045)],2),9).en((x+.030*math.cos(k*2.2),y-.14-.045*k,z+.030*math.sin(k*2.2)),rot(.5*math.sin(k*2.2),0,.5*math.cos(k*2.2))),'liso','crema',.08)
# ---- rancho y pañol de velas
MES=(-1.70,4.55,-1.0,5.85);ARC=[(1,5.72),(1,6.28),(1,6.84),(-1,6.28),(-1,6.84)]
def rancho(P):
    x0,z0,x1,z1=MES;xm,zm=(x0+x1)/2,(z0+z1)/2;y=YS+.74
    for k in range(3):P(caja((x0+.117+.233*k,y-.02,zm),(.230,.040,z1-z0),b=.009),'roble','claro',.07)
    for s in(1,-1):
        P(caja((xm,y-.075,zm+s*.48),(.58,.07,.07),b=.010),'roble','roble2')
        for q in(1,-1):P(barre([[xm+q*.10,y-.06,zm+s*.48],[xm+q*.26,YS+.02,zm+s*.48]],redondo(.08,.07,.010),(0,0,1)),'roble','roble2')
        P(caja((xm+s*.36,y+.012,zm),(.022,.05,z1-z0),b=.006),'roble','oscura')
    P(tubo([(xm,YS+.28,zm-.48),(xm,YS+.28,zm+.48)],.028,9),'roble','roble2')
    for x in(x0-.29,):   # banco del lado del costado; del otro, dos taburetes
        P(caja((x,YS+.43,zm),(.27,.045,z1-z0-.06),b=.012),'roble','claro')
        for s in(1,-1):P(caja((x,YS+.21,zm+s*.48),(.22,.41,.05),b=.012),'roble','roble2')
    for x,z in((-.92,4.78),(-1.35,4.30)):
        with P.en((x,YS,z),ry=z):
            P(torno(suave([(.001,.40),(.15,.405),(.17,.42),(.17,.44),(.155,.45),(.001,.445)],2),22),'roble','roble')
            for q in range(3):a=q*2*PI/3;P(tubo([(.09*math.cos(a),.41,.09*math.sin(a)),(.145*math.cos(a),0,.145*math.sin(a))],[.018,.014],9),'roble','oscura')
    # la partida a medias: cartas, dados, monedas, jarras, pan y una vela
    r=np.random.default_rng(41);y+=.001
    for i in range(5):P(caja((xm+.16-.022*i,y+.003+.0012*i,zm-.18+.030*i),(.062,.0012,.095),rot(0,.5-.22*i,0),.0004),'liso','papel',.03)
    for i in range(4):P(caja((xm-.14+.02*i,y+.003+.0012*i,zm+.10-.035*i),(.062,.0012,.095),rot(0,2.2+.3*i,0),.0004),'liso',('papel','rojo')[i%2],.03)
    P(caja((xm+.02,y+.010,zm-.02),(.064,.018,.097),rot(0,.3,0),.002),'liso','rojo')
    for i,(a,b) in enumerate(((.10,.16),(.145,.13))):
        c=A([xm+a,y+.011,zm+b]);R=rot(0,i*.7,0);P(caja(c,(.020,.020,.020),R,.003),'liso','loza',.02)
        for k in range(3+i):P(torno([(.0022,0),(.0022,.0006)],7).en(c+R@A([(-.005,.005,0,.005,-.005)[k],.0100,(-.005,.005,0,-.005,.005)[k]])),'liso','negro',0)
    for i in range(9):P(torno([(.012,0),(.013,.001),(.013,.0025),(.012,.0032)],14).en((xm+r.uniform(-.05,.06),y+(.0033*(i%3) if i>5 else 0),zm+.02+r.uniform(-.10,.08))),'bronce','bronce',.1)
    for x,z in((x0+.12,4.86),(x1-.13,5.10),(x1-.12,5.62)):
        P(torno(suave([(.001,0),(.044,.002),(.047,.02),(.040,.10),(.043,.115),(.037,.115),(.036,.02),(.001,.015)],2),16).en((x,y,z)),'bronce','plomo');P(torno([(.036,.085),(.036,.086),(.001,.087)],14).en((x,y,z)),'liso','cuero',0);P(tubo(curva([(x+.040,y+.095,z),(x+.078,y+.085,z),(x+.076,y+.035,z),(x+.042,y+.025,z)],9),.006,7,(0,0,1)),'bronce','plomo')
    P(torno(suave([(.001,0),(.10,.004),(.135,.020),(.131,.024),(.10,.010),(.001,.008)],2),22).en((x0+.17,y,5.62)),'liso','loza');P(torno(suave([(.001,-.002),(.070,.004),(.085,.030),(.06,.062),(.001,.072)],2),18,.72).en((x0+.17,y+.010,5.62),rot(0,.6,0)),'liso','ocre',.03)
    P(torno([(.040,0),(.042,.005),(.012,.012),(.014,.05),(.010,.052)],14).en((xm+.0,y,4.72)),'bronce','bronce');P(torno([(.011,.04),(.011,.13),(.006,.134)],10).en((xm,y,4.72)),'liso','cera');P(torno(suave([(.001,.136),(.010,.150),(.006,.168),(.001,.195)]),9).en((xm,y,4.72)),'luz','cera',0)
    for i,(s,z) in enumerate(ARC):   # un arcón por persona
        x=s*(mp(z+.2,YS+.30)-.30);q=mp(z-.25,YS+.3)-mp(z+.25,YS+.3);cofre(P,x,YS,z,(.40,.32,.48),s*-math.atan2(q,.5),('roble2','roble','forro','oscura','roble2')[i],.07)
    coy(P,1,5.10,7.15,.66,1.70);coy(P,1,5.35,7.30,.66,.96);coy(P,-1,5.70,7.42,.70,1.30)
    # ropa tendida y un par de botas
    a=A([-2.75,1.36,4.16]);b=A([-1.62,1.40,4.16]);soga(P,[a,(a+b)/2-A([0,.05,0]),b],.007,'cabo',12)
    for k,(x,c,w,h) in enumerate(((-2.48,'blanco',.30,.44),(-2.02,'azul',.24,.36))):
        G=[[(x+w*(u-.5),1.345-h*q-.03*abs(u-.5)*(q<.1),4.16+.018*math.sin(u*15+k+q*2)*(.3+q)) for u in np.linspace(0,1,15)] for q in np.linspace(0,1,10)];P(lamina(A(G),.006),'lana' if k else 'lona',c,.03)
def velas(P):
    aduja(P,-.44,8.02,.30,5,.034,YS);aduja(P,.52,7.96,.21,4,.018,YS)
    for i,(x,z,y,l,rr) in enumerate(((0,8.52,YS+.13,.95,.13),(0,8.62,YS+.37,.80,.11),(0,8.74,YS+.58,.70,.09))):   # velas de respeto enrolladas
        q=np.linspace(-l/2,l/2,11);P(barre([[x+u,y,z] for u in q],[(rr*math.cos(t)*(1+.05*math.sin(5*t)),rr*.92*math.sin(t)*(1+.05*math.cos(4*t))) for t in np.arange(18)*2*PI/18],(0,1,0),[.4,.85,1,1,1.02,1,1.02,1,1,.85,.4]),'lona','lona' if i%2 else 'lona2',.02)
        for u in(-l*.3,0,l*.3):P(aro(rr*1.03,.007,20,6).en((x+u,y,z),rot(0,0,PI/2)),'cabo','cabo2',soga=.007)
    for s in(1,-1):
        for i,z in enumerate((7.72,8.02,8.32)):
            x=s*(mp(z,.70)-.03)
            if abs(x)>.35:P(tubo([(x+s*.03,.70,z),(x-s*.06,.72,z)],.010,7),'hierro','hierro');madeja(P,x-s*.05,.68,z,.075,.44,5,g=.012,ry=PI/2) if i%2==0 else motonera(P,(x-s*.05,.58,z),(0,-1,.1),1.15)
# ---- cámara
def mosquete(P,o,R):
    with P.en(o,R):
        P(cose([[(-w,y,z0),(w,y,z0),(w,y,z1),(-w,y,z1)] for y,w,z0,z1 in((0,.018,-.075,.035),(.05,.022,-.070,.034),(.26,.018,-.030,.026),(.36,.019,-.010,.026),(.55,.020,-.014,.024),(1.10,.015,-.012,.012))]),'roble','oscura',.04);P(tubo([(0,.42,.024),(0,.75,.024),(0,1.36,.022)],[.015,.0125,.0105],10,(1,0,0)),'hierro','plomo')
        P(caja((.021,.44,.018),(.010,.13,.035),b=.003),'hierro','hierro2');P(tubo(curva([(.028,.47,.02),(.032,.50,.045),(.030,.485,.062)],6),.006,6,(1,0,0)),'hierro','hierro2');P(tubo(curva([(0,.33,-.012),(0,.36,-.045),(0,.42,-.045),(0,.44,-.014)],8),.004,6,(1,0,0)),'bronce','bronce')
        for y in(.70,1.05):P(torno([(.017,-.01),(.0175,-.01),(.0175,.01),(.017,.01)],12).en((0,y,.018)),'bronce','bronce')
def alfanje(P,o,R):
    with P.en(o,R):P(cose([[(0,y,z0),(.0035,y,(z0+z1)/2),(0,y,z1),(-.0035,y,(z0+z1)/2)] for y,z0,z1 in((0,-.018,.018),(-.25,-.012,.026),(-.48,.002,.040),(-.62,.030,.042))]),'hierro','plomo');P(tubo([(0,0,0),(0,.115,-.008)],[.013,.015],9,(1,0,0)),'liso','cuero');P(tubo(curva([(0,.115,0),(0,.09,.05),(0,.03,.055),(0,.0,.012)],9),.006,7,(1,0,0)),'bronce','bronce');P(torno([(.001,-.004),(.036,-.003),(.036,.003),(.001,.004)],14).en((0,.0,0)),'bronce','bronce')
def armero(P):
    z0,z1=-7.95,-6.25;y=YCAM;x=lambda z,h:mp(z,h)-.03
    for h,t in((y+.06,.16),(y+.62,.10),(y+1.22,.10)):zz=np.linspace(z0,z1,7);P(barre([[x(z,h)-.09,h,z] for z in zz],redondo(.20 if t>.1 else .10,.06,.012),(0,1,0)),'roble','roble2',.04)
    for z in(z0+.02,z1-.02):P(barre([[x(z,h)-.05,h,z] for h in(y+.02,y+.7,y+1.36)],redondo(.10,.07,.012),(0,0,1)),'roble','oscura')
    for i,z in enumerate(np.linspace(z0+.16,z1-.60,5)):p=A([x(z,y+.6)-.115,y+.095,z]);mosquete(P,p,rot(0,-PI/2,0)@rot(-.03*0,0,0))
    for i,z in enumerate((-6.74,-6.60,-6.46)):alfanje(P,(x(z,y+1.2)-.16,y+1.10,z),rot(0,PI*.5*0,0));P(tubo([(x(z,y+1.22)-.12,y+1.14,z),(x(z,y+1.22)-.19,y+1.15,z)],.007,6),'hierro','hierro')
    # frascos de pólvora y bolsas de bala en la repisa
    for i,z in enumerate((-6.72,-6.52)):P(torno(suave([(.004,-.10),(.030,-.07),(.036,0),(.024,.06),(.010,.09),(.010,.11),(.001,.112)],2),12,.6).en((x(z,y+.66)-.09,y+.76,z),rot(0,.4,.2)),'liso' if i else 'bronce','cuero' if i else 'bronce')
def camara(P):
    dy=YCAM-YS
    with P.en((0,dy,-3.70)):mesa_cartas(P)
    # alfombra
    G=lambda a,b,y,r=0.:lamina(A([[(a*u,YCAM+y+.0015*math.sin(u*19)*math.cos(q*15),-8.42+b*q) for u in np.linspace(-1,1,13)] for q in np.linspace(-1,1,13)]),.006)
    P(G(1.18,1.02,.012),'lana','rojo',.02);P(G(1.05,.89,.0150),'lana','ocre',.02);P(G(1.01,.85,.0172),'lana','azul',.02);P(G(.84,.68,.0194),'lana','rojo',.02)
    # banco de popa, con cajones y cojín
    zb=-9.98;w=mp(-10.1,YCAM+.3)-.02;y=YCAM
    P(caja((0,y+.42,zb),(2*w,.045,.70),b=.014),'roble','roble2',.04);m=8
    for i in range(m):
        x=(-1+(2*i+1)/m)*(w-.04);l=2*(w-.04)/m;P(caja((x,y+.205,zb+.315),(l-.012,.39,.030),b=.008),'roble','roble',.05);P(caja((x,y+.205,zb+.334),(l-.13,.26,.020),b=.010),'roble','roble2',.04);P(torno([(.010,0),(.016,.012),(.001,.02)],12).en((x,y+.30,zb+.344),rot(PI/2)),'bronce','bronce')
    cj=cojines(P);cj(-w+.05,-.02,y+.443,zb-.01,.60,.115,'rojo');cj(.02,w-.05,y+.443,zb-.01,.60,.115,'rojo')
    for x,c,r_ in((-w+.30,'verde',.35),(w-.32,'azul',-.4),(w-.72,'ocre',.2)):
        with P.en((x,y+.70,zb-.18),rot(-.55,r_,0)):cj(-.17,.17,-.0,0,.32,.12,c,2,2)
    ang=math.atan2(mp(-7.6,YCAM+.5)-mp(-9.4,YCAM+.5),1.8);xl=-(mp(-8.55,YCAM+.42)-.40)
    with P.en((xl,dy,-8.55),ry=ang*1.0):
        with P.en((1.44,0,4.75)):litera(P)
    # estante de libros sobre la cama
    z0,z1=-9.35,-7.75;y=YCAM+1.30;zz=np.linspace(z0,z1,6);p=A([[-(mp(z,y)-.14),y,z] for z in zz]);P(barre(p,redondo(.22,.028,.008)),'roble','roble2');P(barre(p+A([.105,.10,0]),redondo(.014,.022,.005)),'bronce','bronce')
    for z in(z0,(z0+z1)/2,z1):x=-(mp(z,y)-.14);P(caja((x,y+.13,z),(.22,.26,.026),b=.008),'roble','oscura')
    r=np.random.default_rng(12);z=z0+.05;cs=('cuero','verde','rojo','azul','ocre','cuero','roble2','negro')
    while z<z1-.08:
        g=r.uniform(.028,.055);h=r.uniform(.15,.215)
        if abs(z+g/2-(z0+z1)/2)>.045:x=-(mp(z,y)-.155);P(caja((x,y+.014+h/2,z+g/2),(.145,h,g-.003),b=.005),'liso',cs[r.integers(8)],.08);P(caja((x+.004,y+.014+h/2+.003,z+g/2),(.140,h-.006,g-.013),b=.002),'liso','papel',.03)
        z+=g
        if r.random()<.08:z+=.09
    # aparador con el globo, y arcón del dueño con cinchos de bronce
    za=-7.12;xa=-(mp(za,YCAM+.5)-.27);y=YCAM
    P(caja((xa,y+.42,za),(.46,.80,.74),b=.012),'roble','roble2',.03);P(caja((xa,y+.84,za),(.52,.045,.82),b=.016),'roble','oscura');P(caja((xa,y+.04,za),(.50,.08,.78),b=.014),'roble','oscura')
    for s in(1,-1):P(caja((xa+.238,y+.44,za+s*.18),(.022,.62,.33),b=.010),'roble','roble',.04);P(caja((xa+.250,y+.44,za+s*.18),(.016,.46,.20),b=.010),'roble','oscura',.04);P(torno([(.010,0),(.016,.012),(.001,.02)],12).en((xa+.252,y+.46,za+s*.045),rot(0,0,-PI/2)),'bronce','bronce')
    with P.en((xa,y+.863-0.,za),ry=PI/2):
        with P.en((0,0,7.35)):globo_y_libros(P,0.) if False else None
    yy=y+.863;P(torno(suave([(.075,0),(.085,.01),(.03,.025),(.018,.06),(.03,.075)],2),18).en((xa,yy,za-.18)),'roble','oscura');P(torno([(.115*math.sin(q),.195-.115*math.cos(q)) for q in np.linspace(.02,PI-.02,16)],28).en((xa,yy,za-.18),rot(0,.4,.35)),'liso','papel',.02);P(aro(.130,.007,32,7).en((xa,yy+.195,za-.18),rot(0,0,1.25)),'bronce','bronce')
    r=np.random.default_rng(77)
    for i in range(14):t=r.uniform(0,2*PI);h=r.uniform(-.7,.7);q=math.sqrt(1-h*h);d=A([q*math.cos(t),h,q*math.sin(t)]);u=nz(np.cross(d,[0,1.,.01]));R=np.stack([u,d,np.cross(u,d)],1);P(torno([(.018+.018*r.random(),-.002),(.016,.0012),(.001,.0014)],9,.6+.6*r.random()).en(A([xa,yy+.195,za-.18])+d*.1145,R),'liso','verde',.12)
    P(torno(suave([(.001,0),(.055,.003),(.060,.04),(.050,.10),(.018,.15),(.016,.21),(.020,.215),(.014,.225),(.001,.225)],2),18).en((xa-.05,yy,za+.14)),'liso','verde')
    for i in range(2):P(torno(suave([(.001,0),(.028,.003),(.006,.012),(.005,.05),(.028,.075),(.030,.115),(.026,.115),(.001,.07)],2),14).en((xa+.09,yy,za+.10+.14*i)),'bronce','plomo')
    za=-9.02;xa=mp(za,YCAM+.2)-.32;cofre(P,xa,YCAM,za,(.52,.42,.90),-ang,'roble2',.13,'bronce')
    with P.en((2.86,YCAM-YS+.66,ZA-.075+3.29)):percha(P)
    # barandilla de los peldaños que bajan a la bodega
    pf=suave([(.030,0),(.034,.02),(.028,.14),(.020,.18),(.026,.30),(.022,.46),(.030,.60),(.026,.64),(.028,.68)],3);a,b,z2=PZ
    for x in(a-.05,b+.05):
        for z in np.linspace(z2+.03,ZA-.12,5):P(torno(pf,12).en((x,YCAM,z)),'roble','oscura',.04)
        P(barre([[x,YCAM+.70,z] for z in np.linspace(z2-.04,ZA-.04,5)],redondo(.070,.045,.016,2)),'roble','claro',.03);P(caja((x,YCAM-.03,(z2+ZA)/2),(.07,.12,ZA-z2),b=.012),'roble','oscura')
        P(caja((x-.0,(YS+YCAM)/2-.03,(z2+ZA)/2),(.035,YCAM-YS-.06,ZA-z2-.02),b=.008,eje=2),'roble','forro',.05)
    P(caja(((a+b)/2,(YS+YCAM)/2-.02,z2-.015),(b-a+.10,YCAM-YS-.04,.035),b=.008),'roble','forro',.05)
def forro_popa(P):
    """el espejo por dentro: tablas, las cuatro ventanas con sus cortinillas"""
    R=rot(-.188,0,0);y0=YCAM+.02;zi=lambda y:tz(y)+.085
    def tabla(x0,x1,a,b,col='roble'):
        if x1-x0>.03:P(caja(((x0+x1)/2,(a+b)/2,zi((a+b)/2)),(x1-x0-.004,(b-a-.004)/math.cos(.188),.030),R,.007,0),'roble',col,.08)
    w=lambda y:tw(y)-.10
    for a,b in zip(np.linspace(y0,.98,5)[:-1],np.linspace(y0,.98,5)[1:]):tabla(-w(a),w(a),a,b,'roble2')
    e=[None]+[q for x in VX for q in(x-.36,x+.36)]+[None]
    for a,b in zip(np.linspace(.98,1.98,6)[:-1],np.linspace(.98,1.98,6)[1:]):
        for k in range(0,len(e),2):tabla(-w(a) if e[k] is None else e[k],w(a) if e[k+1] is None else e[k+1],a,b)
    for a,b in zip(np.linspace(1.98,2.86,5)[:-1],np.linspace(1.98,2.86,5)[1:]):tabla(-w(a),w(a),a,b)
    for sx in VX:
        z=tz(VY)+.055
        for dx in(-.107,.107):P(caja((sx+dx,VY,z),(.024,.86,.026),R,b=.006),'pintada','crema')
        for dy in(-.255,-.085,.085,.255):P(caja((sx,VY+dy,tz(VY+dy)+.055),(.66,.022,.024),b=.006),'pintada','crema')
        for d in(-.365,.365):P(caja((sx+d,VY,z+.045),(.085,1.02,.06),R,b=.014),'roble','oscura')
        for d in(-.50,.50):P(caja((sx,VY+d,tz(VY+d)+.105),(.84,.075,.075),b=.014),'roble','oscura')
        for s in(1,-1):
            G=[[(sx+s*(.33-.11*k*(.35+.65*abs(2*q-1)**1.3)),VY+.44-.84*q,tz(VY+.44-.84*q)+.135+.014*math.sin(k*19)) for k in np.linspace(0,1,15)] for q in np.linspace(0,1,14)];P(lamina(A(G),.006),'lana','rojo',.02)
        P(tubo([(sx-.40,VY+.455,tz(VY+.455)+.14),(sx+.40,VY+.455,tz(VY+.455)+.14)],.010,9),'bronce','bronce')
def frente_dentro(P):
    """el frente del alcázar, visto desde la cámara"""
    w=mp(ZA-.05,2.3)
    top=lambda x,z:float(yq(x,z))-.06
    for a,b in((-w,-.53),(.53,w)):
        n=round((b-a)/.17)
        for i in range(n):
            x0,x1=a+(b-a)*i/n,a+(b-a)*(i+1)/n;m=(x0+x1)/2
            tr=((1.62,top(m,ZA)),) if not .98<abs(m)<1.46 else ((1.62,2.00),(2.46,top(m,ZA)))
            for lo,hi in tr:P(caja((m,(lo+hi)/2,ZA-.048),(x1-x0-.004,hi-lo,.026),b=.007,eje=1),'roble','roble',.08)
    P(caja((0,1.60,ZA-.06),(2*w,.10,.06),b=.014),'roble','oscura')
def interior(P):
    with P.grupo('interior'):
        solado(P,ZA+.02,8.95,YS,piso);solado(P,-10.42,ZA-.0,YCAM,pisoc,PZ,6)
        yA=float(yc(0,ESC_[2]));escala(P,ESC_[2],yA,ESC_[3]-.05,YS,11)
        yA=float(yc(0,PRO[3]));escala(P,PRO[3]-.02,yA,PRO[2]+.03,YS,11,.60,0,.13)
        yA=float(yc(0,ZA));escala(P,ZA-.02,yA,-6.62,YCAM,7,.80)
        escala(P,PZ[2],YCAM,ZA-.0,YS,6,.72,(PZ[0]+PZ[1])/2,.21)
        # mamparo de la cámara: por debajo, la puerta a los peldaños
        w=mp(ZA,.9);pared(P,(-w,ZA),(w,ZA),lambda x,z:fondo_(x,z),lambda x,z:largo(x,z)-.02,(PZ[0]+w,PZ[1]+w),tr=(-.35,.98),alto=1.98);hoja_puerta(P,(PZ[0]-.05,YS,ZA+.075),0.,.70,1.90,-1);frente_dentro(P);forro_popa(P)
        for z,puerta in((MR,(-1.52,.62)),(MV,(-.42,.42))):
            w=mp(z,1.1);pared(P,(-w,z),(w,z),lambda x,z:fondo_(x,z),lambda x,z:largo(x,z)-.12,(puerta[0]+w,puerta[1]+w),tr=(-.35,.98),alto=2.02 if z==MR else 1.95)
        banco(P);tablas_de_obra(P);polvora(P);bodega(P);fogon(P);loza(P);rancho(P);velas(P);bomba(P);armero(P);camara(P)
        # coyes de respeto enrollados en la bodega, a estribor, por encima de la cabeza de nadie
        for i,(z0,y) in enumerate(((-.95,1.02),(.35,1.02))):
            zz=np.linspace(z0,z0+1.05,15);x=lambda z:-(mp(z,y)-.14);P(barre([[x(z),y,z] for z in zz],[(.105*math.cos(t)*(1+.05*math.sin(5*t)),.095*math.sin(t)*(1+.05*math.cos(4*t))) for t in np.arange(18)*2*PI/18],(0,1,0),[.35,.75,.95,1,1.02,1,.98,1,1.02,1,.98,1,.95,.75,.35]),'lona','lona' if i%2 else 'lona2',.02)
            for q in np.linspace(z0+.13,z0+.92,6):P(aro(.108,.007,22,6).en((x(q),y,q),rot(PI/2)),'cabo','cabo2',soga=.007)
        for i,z in enumerate((-.7,.05,.8,1.55)):x=mp(z,1.05)-.10;P(torno([(.012,-.09),(.015,0),(.011,.012)],9).en((x,1.07,z),rot(0,0,PI/2-.3)),'roble','claro');madeja(P,x-.05,1.05,z,.085+.01*(i%2),.42+.05*(i%3),5,g=.013)
    with P.grupo('mecha'):   # el resto del palo, bajo cubierta. Aparte: se quita de en medio al darle a la bomba
        yt=YS+1.39;P(tubo([[0,YS-.05,ZM],[0,.1,ZM],[0,yt-.012,ZM],[0,yt,ZM]],[.21,.21,.21,.200],26,(0,0,1)),'roble','palo',0,.8);[P(torno([(r-.0035,yt-.0005),(r,yt+.0012),(r+.0035,yt-.0005)],26).en((0,0,ZM)),'roble','roble2',0) for r in(.028,.060,.092,.122,.15,.178)]
        P(torno(suave([(.36,0),(.36,.10),(.29,.14),(.23,.145)],2),26).en((0,YS,ZM)),'roble','oscura')
        for y in(-.15,.46):P(torno([(.208,-.03),(.224,-.028),(.224,.028),(.208,.03)],28).en((0,y,ZM)),'hierro','hierro')
    for g,o in FAROLES.items():
        with P.grupo(g):y0=o[1];P(tubo(curva([(o[0],y0+.012,o[2]),(o[0]+.016,y0-.004,o[2]),(o[0],y0-.020,o[2])],7),.005,6),'hierro','hierro');P(tubo([(o[0],y0-.012,o[2]),(o[0],y0-.12,o[2])],.0045,6,(0,0,1)),'hierro','hierro');farol(P,o[0],y0-.12-.42,o[2],1.,True)
    with P.grupo('interior'):
        for g,o in FAROLES.items():P(torno([(.020,0),(.024,.006),(.010,.014)],10).en((o[0],o[1]+.008,o[2]),rot(PI)),'hierro','hierro')
fb=lambda x,z,d=0.:(x,float(yc(x,z))-.195+d,z)
FAROLES=dict(farolA=fb(.0,-8.45,MESETA),farolB=fb(-1.55,-.10),farolC=fb(-1.35,5.05),farolD=fb(-1.75,-2.95),farolE=fb(1.55,1.80))
